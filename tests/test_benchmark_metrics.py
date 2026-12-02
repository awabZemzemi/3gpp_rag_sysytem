from math import log2
from types import SimpleNamespace
from unittest.mock import Mock

import pytest
from groq.types.chat import ChatCompletion

from evaluation.benchmark_metrics import (
    classification,
    retrieval_metrics,
    section_id,
    section_qrels,
)
from evaluation.run_benchmark import Checkpoint, Provider, delay_seconds


def chunk(identifier, section, title, specification="TS 24.501"):
    return {
        "chunk_id": identifier,
        "specification_id": specification,
        "version": "18.14.0",
        "section_number": section,
        "section_title": title,
    }


def test_section_metrics_deduplicate_chunks_but_keep_repeated_clause_titles():
    paging = chunk("paging-a", "8.2.6.35", "Paging restriction")
    same = paging | {"chunk_id": "paging-b"}
    service = chunk("service", "8.2.6.35", "Service-level-AA container")
    unjudged = chunk("other", "1", "Scope")
    chunks = {row["chunk_id"]: row for row in (paging, same, service, unjudged)}
    grades = section_qrels(
        [
            {"chunk_id": "paging-a", "grade": 1},
            {"chunk_id": "paging-b", "grade": 2},
            {"chunk_id": "service", "grade": 1},
        ],
        chunks,
    )
    assert grades[section_id(paging)] == 2
    assert len(grades) == 2
    result = retrieval_metrics(
        [unjudged, service, paging, same], [unjudged, service, paging, same], grades
    )
    assert result["candidate_recall@20"] == result["recall@3"] == result["recall@10"] == 1
    assert result["mrr@5"] == result["mrr@10"] == 0.5
    assert result["precision@5"] == 0.4
    assert result["ndcg@5"] == pytest.approx((1 / log2(3) + 3 / 2) / (3 + 1 / log2(3)))


def test_routing_metrics_use_the_effective_route_including_fallback():
    rows = [
        {"expected_route": "TS_23_501", "decision": {"route": "TS_23_501", "fallback_used": False}},
        {"expected_route": "TS_24_501", "decision": {"route": "BOTH", "fallback_used": True}},
        {"expected_route": "BOTH", "decision": {"route": "BOTH", "fallback_used": False}},
    ]
    result = classification(rows)
    assert result["accuracy"] == 2 / 3
    assert result["macro_f1"] == pytest.approx((1 + 0 + 2 / 3) / 3)
    assert result["fallback_frequency"] == 1 / 3
    assert result["confusion_matrix"]["TS_24_501"]["BOTH"] == 1


def test_checkpoints_require_resume_and_preserve_existing_records(tmp_path):
    state = Checkpoint(tmp_path, {"test": "hash"}, {"top_k": 10}, False)
    state.record("dense", "A01", {"hits": []})
    with pytest.raises(ValueError, match="Use --resume"):
        Checkpoint(tmp_path, {"test": "hash"}, {"top_k": 10}, False)
    with pytest.raises(ValueError, match="changed"):
        Checkpoint(tmp_path, {"test": "other"}, {"top_k": 10}, True)
    state = Checkpoint(tmp_path, {"test": "hash"}, {"top_k": 10}, True)
    assert state.data["dense"]["records"]["A01"]["hits"] == []
    with pytest.raises(ValueError, match="Duplicate result"):
        state.record("dense", "A01", {"hits": []})


@pytest.mark.parametrize(
    ("value", "seconds"), [("1m26.4s", 86.4), ("45ms", 0.045), ("12", 12), ("", 0)]
)
def test_parse_reset_intervals(value, seconds):
    assert delay_seconds(value) == pytest.approx(seconds)


@pytest.mark.parametrize("repair", [False, True])
def test_resume_reuses_successful_provider_completion(monkeypatch, tmp_path, repair):
    reply = ChatCompletion.model_validate(
        {
            "id": "test",
            "object": "chat.completion",
            "created": 0,
            "model": "test",
            "choices": [
                {
                    "index": 0,
                    "finish_reason": "stop",
                    "message": {"role": "assistant", "content": "answer"},
                }
            ],
        }
    )
    raw = SimpleNamespace(parse=lambda: reply, status_code=200, headers={})
    send = Mock(return_value=raw)
    completions = SimpleNamespace(create=None, with_raw_response=SimpleNamespace(create=send))
    monkeypatch.setattr(
        "evaluation.run_benchmark.get_groq_client",
        lambda: SimpleNamespace(chat=SimpleNamespace(completions=completions)),
    )
    store = Checkpoint(tmp_path, {}, {}, False)
    provider = Provider()
    payload = '{"question":"Test","sources":[]}'
    kwargs = {"model": "test", "messages": [{"role": "user", "content": payload}]}
    requests = [kwargs]
    if repair:
        requests.append(
            kwargs | {"messages": [{"role": "system", "content": "Repair."}, *kwargs["messages"]]}
        )
    with provider.trace(store, "generation", "A01") as events:
        for request in requests:
            assert completions.create(**request) == reply
        assert [event["context_sent"] for event in events] == [payload] * len(requests)
    store = Checkpoint(tmp_path, {}, {}, True)
    with provider.trace(store, "generation", "A01") as events:
        for request in requests:
            assert completions.create(**request) == reply
        assert all(event["resumed"] is True for event in events)
    assert [call.kwargs for call in send.call_args_list] == requests
