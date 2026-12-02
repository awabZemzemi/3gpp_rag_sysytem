import json
from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import Mock

import httpx
import pytest
from groq import APIStatusError, APITimeoutError

from src.generation import answer, context
from src.retrieval import cli
from src.retrieval import reranker as cross_encoder
from src.retrieval.router import RoutingDecision


def _hit(chunk_id: str, text: str, spec: str = "TS 23.501") -> dict:
    return {
        "chunk_id": chunk_id,
        "specification_id": spec,
        "release": 18,
        "version": "18.12.0" if spec == "TS 23.501" else "18.14.0",
        "section_number": "6.2.1" if spec == "TS 23.501" else "10.2",
        "section_title": "AMF" if spec == "TS 23.501" else "Timers",
        "text": text,
        "score": 0.6,
    }


@pytest.fixture(autouse=True)
def fake_tokenizer(monkeypatch):
    encoder = SimpleNamespace(encode_ordinary=lambda text: text.encode("utf-8"))
    monkeypatch.setattr(context.tiktoken, "get_encoding", lambda name: encoder)


@pytest.fixture
def groq_create(monkeypatch):
    client = Mock()
    monkeypatch.setattr(answer, "get_groq_client", lambda: client)
    return client.chat.completions.create


def _reply(text: str, insufficient: bool = False):
    return SimpleNamespace(
        choices=[
            SimpleNamespace(
                message=SimpleNamespace(
                    content=json.dumps(
                        {
                            "answer": text,
                            "insufficient_evidence": insufficient,
                        }
                    )
                )
            )
        ]
    )


def test_french_question_uses_english_evidence_and_original_citations(monkeypatch, groq_create):
    question = "Comment fonctionne le temporisateur T3510 ?"
    hit = _hit("timer", "T3510 | 15 s", "TS 24.501")
    model = Mock()
    model.predict.return_value = [0.9]
    monkeypatch.setattr(cross_encoder, "_load_model", lambda *_: model)
    ranked = cross_encoder.rerank(question, [hit], 1, cross_encoder.RerankConfig())
    assert model.predict.call_args.args[0] == [(question, "Timers\n\nT3510 | 15 s")]
    evidence = context.build_context(question, ranked, 2400)
    groq_create.return_value = _reply("Timer T3510 runs for 15 seconds [S1].")
    result = answer.generate_answer(evidence, 512)
    messages = groq_create.call_args.kwargs["messages"]
    assert "Always write the answer in English" in messages[0]["content"]
    assert json.loads(messages[1]["content"])["question"] == question
    assert result.answer == "Timer T3510 runs for 15 seconds [S1]."
    assert [
        (r.source_id, r.specification_id, r.section_number, r.chunk_id) for r in result.citations
    ] == [("S1", "TS 24.501", "10.2", "timer")]


def test_french_question_exact_refusal_and_french_output_guard(groq_create):
    evidence = context.build_context("Quel est le rôle de l'AMF ?", [_hit("a", "AMF")], 2400)
    groq_create.return_value = _reply("", insufficient=True)
    result = answer.generate_answer(evidence, 512)
    assert result.answer == "I could not find this information in the documents"
    assert result.citations == []
    groq_create.return_value = _reply("Le rôle de l'AMF est décrit dans la section [S1].")
    result = answer.generate_answer(evidence, 512)
    assert result.answer == answer.UNAVAILABLE
    assert result.citations == []


def test_context_keeps_rank_and_metadata_skipping_duplicate_or_oversized_passages():
    first = _hit("a", "AMF supports NAS signalling.")
    timer = _hit("b", "T3510 | 15 s\nT3511 | 10 s", "TS 24.501")
    huge = _hit("large", "Large table | " * 3000)
    budget = context.build_context("Question?", [first, timer], 3000).token_count
    result = context.build_context(
        "Question?",
        [first, _hit("duplicate", "AMF supports   NAS signalling."), huge, timer],
        budget,
    )
    assert list(result.sources) == ["S1", "S2"]
    assert result.sources["S1"].chunk_id == "a"
    assert result.sources["S2"].text == timer["text"]
    assert result.sources["S2"].release == 18 and result.sources["S2"].version == "18.14.0"
    assert len(result.payload.encode()) == result.token_count <= budget
    assert json.loads(result.payload)["question"] == "Question?"
    assert context.build_context("Question?", [first], 1).sources == {}


def test_context_escapes_literal_harmony_control_tokens():
    question = "What is <|channel|>?"
    text = "Passage with <|end|> control text."
    result = context.build_context(question, [_hit("a", text)], 1000)
    assert "<|" not in result.payload
    assert json.loads(result.payload)["sources"][0]["text"] == text
    assert json.loads(result.payload)["question"] == question


def test_generation_returns_only_cited_sources_in_first_citation_order(groq_create):
    evidence = context.build_context(
        "Question?", [_hit("a", "AMF"), _hit("b", "Timer", "TS 24.501"), _hit("c", "Other")], 3000
    )
    groq_create.return_value = _reply("The timer is specified here [S2].\n\nSee AMF [S1] [S2].")
    result = answer.generate_answer(evidence, 420)
    assert not result.fallback_used and not result.insufficient_evidence
    assert [citation.source_id for citation in result.citations] == ["S2", "S1"]
    assert result.citations[0].model_dump() == {
        "source_id": "S2",
        "chunk_id": "b",
        "specification_id": "TS 24.501",
        "release": 18,
        "version": "18.14.0",
        "section_number": "10.2",
        "section_title": "Timers",
    }
    kwargs = groq_create.call_args.kwargs
    assert kwargs["messages"][-1]["content"] == evidence.payload
    assert kwargs["max_completion_tokens"] == 420 and kwargs["model"] == "openai/gpt-oss-120b"
    groq_create.assert_called_once()


@pytest.mark.parametrize(
    ("text", "reason"),
    [
        ("Claim [S1] and [S7].", "invalid_citations"),
        ("Claim [S1, S2].", "invalid_citations"),
        ("Claim [S1", "invalid_citations"),
        ("Claim [X1].", "invalid_citations"),
        ("Claim with no source.", "uncited_answer"),
        ("[S1]", "uncited_answer"),
        ("Claim [S1].\n\nUnsupported procedure.", "uncited_answer"),
        ("- Claim [S1].\n- Unsupported procedure.", "uncited_answer"),
    ],
)
def test_invalid_or_missing_citations_suppress_generated_text(groq_create, text, reason):
    evidence = context.build_context("Question?", [_hit("a", "AMF")], 1000)
    groq_create.return_value = _reply(text)
    result = answer.generate_answer(evidence, 512)
    assert result.fallback_reason == reason and result.fallback_used
    assert result.answer == answer.UNAVAILABLE and result.citations == []
    assert result.generation_api_requests == groq_create.call_count == 2


@pytest.mark.parametrize(
    "first_draft", ["Segregation and QFI are in octet m+2 [S7].", "No source."]
)
def test_citation_repair_keeps_supported_partial_answer(groq_create, first_draft):
    evidence = context.build_context(
        "Which octet has Segregation and QFI, and how is that traffic handled?",
        [_hit("rule", "Segregation | QFI | octet m+2", "TS 24.501")],
        1000,
    )
    supported = "Segregation and QFI are in octet m+2 [S1]."
    groq_create.side_effect = [_reply(first_draft), _reply(supported, insufficient=True)]
    result = answer.generate_answer(evidence, 512)
    assert result.answer == f"{supported}\n\n{answer.PARTIAL_EVIDENCE}"
    assert result.insufficient_evidence and not result.fallback_used
    assert [(ref.source_id, ref.chunk_id) for ref in result.citations] == [("S1", "rule")]
    assert result.generation_api_requests == groq_create.call_count == 2
    first, retry = (call.kwargs["messages"] for call in groq_create.call_args_list)
    assert retry[-1] == first[-1] == {"role": "user", "content": evidence.payload}
    assert retry[0]["content"] != first[0]["content"]
    assert first_draft not in retry[0]["content"]


def test_citation_repair_can_abstain_or_report_provider_failure(groq_create):
    evidence = context.build_context("Question?", [_hit("a", "AMF")], 1000)
    invalid = _reply("Claim [S7].")
    groq_create.side_effect = [invalid, _reply("", insufficient=True)]
    result = answer.generate_answer(evidence, 512)
    assert result.answer == answer.INSUFFICIENT
    assert result.insufficient_evidence and not result.fallback_used and not result.citations
    assert result.generation_api_requests == 2

    groq_create.side_effect = [
        invalid,
        APITimeoutError(request=httpx.Request("POST", "https://api.groq.com")),
    ]
    result = answer.generate_answer(evidence, 512)
    assert result.fallback_reason == "timeout" and result.generation_api_requests == 2


def test_partial_evidence_keeps_supported_answer(groq_create):
    evidence = context.build_context("Question?", [_hit("a", "AMF")], 1000)
    groq_create.return_value = _reply("The AMF handles NAS signalling [S1].", insufficient=True)
    partial = answer.generate_answer(evidence, 512)
    assert partial.insufficient_evidence
    assert partial.answer == (
        "The AMF handles NAS signalling [S1].\n\n"
        "The retrieved 3GPP evidence is insufficient to answer this question fully."
    )
    assert len(partial.citations) == 1 and partial.citations[0].chunk_id == "a"


@pytest.mark.parametrize(("has_context", "draft_text"), [(False, ""), (True, ""), (True, "[S7]")])
def test_full_abstention_returns_exact_benchmark_refusal(groq_create, has_context, draft_text):
    hits = [_hit("a", "AMF")] if has_context else []
    evidence = context.build_context("Question?", hits, 1000)
    groq_create.return_value = _reply(draft_text, insufficient=True)
    result = answer.generate_answer(evidence, 512)
    assert result.answer == "I could not find this information in the documents"
    assert result.insufficient_evidence and result.citations == []
    assert result.fallback_used == bool(draft_text)
    assert groq_create.call_count == int(has_context) + bool(draft_text)


def test_empty_context_skips_generation(monkeypatch):
    factory = Mock()
    monkeypatch.setattr(answer, "get_groq_client", factory)
    for evidence in (
        context.build_context("Question?", [], 100),
        context.build_context("Question?", [_hit("a", "too big" * 200)], 100),
    ):
        result = answer.generate_answer(evidence, 512)
        assert result.insufficient_evidence and result.generation_api_requests == 0
    factory.assert_not_called()


def test_rate_limited_route_does_not_send_a_second_request(monkeypatch, capsys):
    generation = Mock()
    monkeypatch.setattr(answer, "get_groq_client", generation)
    mocked_retriever = Mock()
    mocked_retriever.search.return_value = [_hit("a", "Evidence")]
    monkeypatch.setattr(cli, "get_keyword_index", lambda: mocked_retriever)
    monkeypatch.setattr(
        cli,
        "route_question",
        lambda question: RoutingDecision(
            route="BOTH",
            rationale="Routing is unavailable.",
            confidence=0,
            fallback_used=True,
            fallback_reason="rate_limited",
            latency_ms=1,
        ),
    )
    cli.run("ask", ["Question?", "--mode", "bm25"])
    result = json.loads(capsys.readouterr().out)
    mocked_retriever.search.assert_called_once_with("Question?", 5, None)
    assert result["fallback_used"] and result["fallback_reason"] == "rate_limited"
    assert result["citations"] == [] and result["generation_api_requests"] == 0
    generation.assert_not_called()


def test_rate_limit_timeout_and_invalid_json(groq_create):
    evidence = context.build_context("Question?", [_hit("a", "AMF")], 1000)
    request = httpx.Request("POST", "https://api.groq.com/")
    for error, reason in (
        (
            APIStatusError(
                "private details", response=httpx.Response(429, request=request), body={}
            ),
            "rate_limited",
        ),
        (APITimeoutError(request=request), "timeout"),
    ):
        groq_create.reset_mock()
        groq_create.side_effect = error
        result = answer.generate_answer(evidence, 512)
        assert result.fallback_reason == reason and result.generation_api_requests == 1
        assert "private details" not in result.model_dump_json()
        groq_create.assert_called_once()
    groq_create.side_effect = None
    groq_create.return_value = SimpleNamespace(
        choices=[SimpleNamespace(message=SimpleNamespace(content="invalid JSON"))]
    )
    assert answer.generate_answer(evidence, 512).fallback_reason == "invalid_response"


def test_ask_uses_existing_router_hybrid_filter_and_reranking(monkeypatch, capsys, groq_create):
    order = []
    decision = RoutingDecision(
        route="TS_24_501", rationale="A NAS timer.", confidence=0.9, latency_ms=1
    )
    monkeypatch.setattr(cli, "route_question", lambda question: order.append("route") or decision)
    dense = Mock()
    keyword = Mock()

    def retrieve(question, limit, specification):
        assert order[0] == "route" and specification == "TS 24.501"
        order.append("retrieve")
        return [_hit("a", "Timer", "TS 24.501")]

    def rerank(question, hits, top_k, config):
        assert order[-1] == "retrieve"
        order.append("rerank")
        return hits

    def generate(**kwargs):
        assert order[-1] == "rerank"
        order.append("generate")
        return _reply("Timer information [S1].")

    dense.search.side_effect = keyword.search.side_effect = retrieve
    monkeypatch.setattr(cli, "open_vector_store", lambda: nullcontext(dense))
    monkeypatch.setattr(cli, "get_keyword_index", lambda: keyword)
    monkeypatch.setattr(cli, "rerank", rerank)
    groq_create.side_effect = generate
    cli.run("ask", ["T3510?", "--mode", "hybrid", "--rerank", "--max-generation-tokens", "300"])
    payload = json.loads(capsys.readouterr().out)
    assert order == ["route", "retrieve", "retrieve", "rerank", "generate"]
    assert payload["question"] == "T3510?" and payload["routing"]["route"] == "TS_24_501"
    assert (
        payload["retrieval_mode"] == "hybrid"
        and payload["citations"][0]["section_number"] == "10.2"
    )
    assert "results" not in payload and groq_create.call_args.kwargs["max_completion_tokens"] == 300
