import json
from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import Mock

import httpx
import pytest
from groq import APIConnectionError, APIStatusError, APITimeoutError

from evaluation.compare_routing import LabelledQuestion, score_retrieval
from src import groq_client
from src.retrieval import cli, router


@pytest.fixture
def groq_create(monkeypatch):
    client = Mock()
    monkeypatch.setattr(router, "get_groq_client", lambda: client)
    return client.chat.completions.create


def _reply(content):
    return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=content))])


@pytest.mark.parametrize(
    ("question", "expected", "specification"),
    [
        ("What is the role of the UPF?", "TS_23_501", "TS 23.501"),
        ("What are the NAS REGISTRATION REQUEST information elements?", "TS_24_501", "TS 24.501"),
        ("How does the AMF's role relate to NAS registration signaling?", "BOTH", None),
        ("Quel est le rôle de l'UPF ?", "TS_23_501", "TS 23.501"),
        ("Quand le temporisateur T3510 expire-t-il ?", "TS_24_501", "TS 24.501"),
        ("Quel est le lien entre le rôle de l'AMF et la signalisation NAS ?", "BOTH", None),
        ("What happens next?", "BOTH", None),
    ],
)
def test_mocked_classifier_routes_original_question(groq_create, question, expected, specification):
    groq_create.return_value = _reply(
        json.dumps(
            {
                "route": expected,
                "rationale": "Classification rationale.",
                "confidence": 0.9,
            }
        )
    )
    result = router.route_question(question)
    assert (result.route, result.specification) == (expected, specification)
    assert result.confidence == 0.9 and not result.fallback_used and result.api_requests == 1
    groq_create.assert_called_once()
    request = groq_create.call_args.kwargs
    assert request["model"] == "openai/gpt-oss-120b"
    assert "English or French" in request["messages"][0]["content"]
    assert request["messages"][-1] == {"role": "user", "content": question}
    assert request["response_format"] == {"type": "json_object"}
    assert request["temperature"] == 0 and request["max_completion_tokens"] <= 384


@pytest.mark.parametrize(
    ("content", "reason"),
    [
        ("not JSON", "invalid_json"),
        ('{"route":"TS_25_501","confidence":0.9,"rationale":"Wrong route"}', "invalid_route"),
        ('{"route":"TS_23_501","confidence":0.5,"rationale":"Uncertain"}', "low_confidence"),
        ('{"route":"TS_23_501","confidence":1.1,"rationale":"Invalid"}', "invalid_response"),
        (None, "invalid_response"),
    ],
)
def test_malformed_or_uncertain_output_searches_both(groq_create, content, reason):
    groq_create.return_value = _reply(content)
    result = router.route_question("A question")
    assert result.route == "BOTH" and result.specification is None
    assert result.fallback_used and result.fallback_reason == reason
    if reason == "low_confidence":
        assert result.model_route == "TS_23_501" and result.confidence == 0.5
    groq_create.assert_called_once()


_REQUEST = httpx.Request("POST", "https://api.groq.com/openai/v1/chat/completions")


@pytest.mark.parametrize(
    ("error", "reason"),
    [
        (APITimeoutError(request=_REQUEST), "timeout"),
        (APIConnectionError(request=_REQUEST), "connection_error"),
        *[
            (
                APIStatusError(
                    "sensitive details",
                    response=httpx.Response(code, request=_REQUEST),
                    body={"error": {"message": "sensitive details"}},
                ),
                reason,
            )
            for code, reason in (
                (429, "rate_limited"),
                (401, "authentication_error"),
                (403, "authentication_error"),
                (404, "model_unavailable"),
                (503, "model_unavailable"),
                (500, "api_error"),
            )
        ],
    ],
)
def test_api_errors_fall_back_without_retry_or_error_body(groq_create, error, reason):
    groq_create.side_effect = error
    result = router.route_question("A question")
    assert result.route == "BOTH" and result.fallback_reason == reason
    assert "sensitive details" not in result.model_dump_json()
    groq_create.assert_called_once()


def test_client_is_lazy_cached_and_rejects_wrong_model(monkeypatch):
    factory = Mock()
    monkeypatch.setattr(groq_client, "Groq", factory)
    monkeypatch.setattr(groq_client, "load_dotenv", Mock())
    groq_client._client.cache_clear()
    try:
        monkeypatch.delenv("GROQ_API_KEY", raising=False)
        with pytest.raises(ValueError, match="Configure GROQ_API_KEY"):
            router.route_question("A question")
        monkeypatch.setenv("GROQ_API_KEY", "test-placeholder")
        monkeypatch.setenv("GROQ_MODEL", "openai/gpt-oss-20b")
        with pytest.raises(ValueError, match="Changing models requires approval"):
            router.route_question("A question")
        factory.assert_not_called()
        monkeypatch.setenv("GROQ_MODEL", router.GROQ_MODEL)
        assert groq_client.get_groq_client() is groq_client.get_groq_client()
        factory.assert_called_once()
        assert factory.call_args.kwargs["max_retries"] == 0
        assert factory.call_args.kwargs["timeout"] == 10.0
    finally:
        groq_client._client.cache_clear()


@pytest.mark.parametrize("mode", ["dense", "bm25", "hybrid"])
def test_routing_precedes_retrieval_and_reranking(monkeypatch, capsys, mode):
    calls = []
    decision = router.RoutingDecision(
        route="TS_24_501",
        rationale="A NAS timer.",
        confidence=0.9,
        latency_ms=1,
    )
    hit = {
        "chunk_id": "nas",
        "score": 0.8,
        "specification_id": "TS 24.501",
        "section_number": "10.2",
        "section_title": "Timers",
        "text": "Timer information",
    }
    dense = Mock()
    bm25 = Mock()

    def retrieve(question, limit, specification):
        assert calls[0] == "route" and specification == "TS 24.501"
        calls.append("retrieve")
        return [hit]

    def rerank(question, hits, top_k, config):
        assert calls[-1] == "retrieve"
        return [hits[0] | {"reranker_score": 2.0}]

    dense.search.side_effect = bm25.search.side_effect = retrieve
    monkeypatch.setattr(cli, "route_question", lambda question: calls.append("route") or decision)
    monkeypatch.setattr(cli, "open_vector_store", lambda: nullcontext(dense))
    monkeypatch.setattr(cli, "get_keyword_index", lambda: bm25)
    monkeypatch.setattr(cli, "rerank", rerank)
    cli.run("search", ["T3510", "--route", "--mode", mode, "--rerank"])
    payload = json.loads(capsys.readouterr().out)
    assert payload["question"] == "T3510" and payload["retrieval_mode"] == mode
    assert (
        payload["routing"]["route"] == "TS_24_501"
        and payload["specification_filter"] == "TS 24.501"
    )
    assert payload["results"][0]["reranker_score"] == 2.0
    assert dense.search.call_count == (mode in {"dense", "hybrid"})
    assert bm25.search.call_count == (mode in {"bm25", "hybrid"})


def test_manual_override_and_disabled_route_never_call_groq(monkeypatch, capsys):
    classify = Mock()
    index = Mock()
    index.search.return_value = []
    monkeypatch.setattr(cli, "route_question", classify)
    monkeypatch.setattr(cli, "get_keyword_index", lambda: index)
    cli.run("search", ["question", "--mode", "bm25", "--route", "--specification", "TS 23.501"])
    assert json.loads(capsys.readouterr().out)["routing"]["source"] == "manual"
    index.search.assert_called_once_with("question", 5, "TS 23.501")
    index.reset_mock()
    cli.run("search", ["question", "--mode", "bm25", "--no-route"])
    assert json.loads(capsys.readouterr().out) == []
    index.search.assert_called_once_with("question", 5, None)
    classify.assert_not_called()


def test_route_command_never_retrieves_and_both_fallback_has_no_filter(monkeypatch, capsys):
    decision = router._fallback("rate_limited", 40.0)
    index = Mock()
    index.search.return_value = []
    monkeypatch.setattr(cli, "route_question", lambda question: decision)
    monkeypatch.setattr(cli, "get_keyword_index", index)
    cli.run("route", ["Test question"])
    assert json.loads(capsys.readouterr().out)["fallback_reason"] == "rate_limited"
    index.assert_not_called()
    monkeypatch.setattr(cli, "get_keyword_index", lambda: index)
    cli.run("search", ["Test question", "--mode", "bm25", "--route"])
    index.search.assert_called_once_with("Test question", 5, None)
    assert json.loads(capsys.readouterr().out)["specification_filter"] is None


def test_metrics_use_unique_clauses_and_flag_out_of_scope_specifications():
    case = LabelledQuestion(
        id="label",
        category="nas",
        question="Timer",
        expected_route="TS_24_501",
        expected_specifications=["TS 24.501"],
        relevant_clauses=[("TS 24.501", "10.2"), ("TS 24.501", "5.1")],
    )
    correct_hit = {"specification_id": "TS 24.501", "section_number": "10.2"}
    wrong_hit = {"specification_id": "TS 23.501", "section_number": "10.2"}
    assert score_retrieval(case, [correct_hit, correct_hit, wrong_hit]) == {
        "specification_selection_correct": False,
        "irrelevant_cross_specification_hits": 1,
        "clause_precision_at_k": 0.5,
        "clause_recall_at_k": 0.5,
    }
