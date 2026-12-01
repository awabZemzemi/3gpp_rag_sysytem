from unittest.mock import Mock

import pytest
from fastapi.testclient import TestClient
from qdrant_client.http.exceptions import ResponseHandlingException

from src import api
from src.generation.context import EvidenceContext, Passage
from src.retrieval import cli
from src.retrieval.router import RoutingDecision

client = TestClient(api.app)
HIT = {
    "specification_id": "TS 24.501",
    "release": 18,
    "version": "18.14.0",
    "section_number": "10.2",
    "section_title": "Timers",
    "section_occurrence": 1,
    "chunk_id": "original-chunk",
    "chunk_index": 3,
    "text": "Table 10.2.1\nT3510 | 15 s",
    "score": 0.031,
    "dense_score": 0.81,
    "reranker_score": 5.2,
}


def test_health_lists_services_and_cors_without_secrets(monkeypatch, tmp_path):
    qdrant = Mock()
    qdrant.collection_exists.return_value = True
    monkeypatch.setattr(api, "QdrantClient", Mock(return_value=qdrant))
    monkeypatch.setattr(api, "groq_configured", lambda: True)
    (tmp_path / "spec-chunks.json").touch()
    monkeypatch.setattr(cli, "PROCESSED_DIR", tmp_path)
    response = client.get("/api/health", headers={"Origin": "http://localhost:5173"})
    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://localhost:5173"
    assert response.json() == {
        "backend": "available",
        "qdrant": "ready",
        "groq": "configured",
        "bm25": "ready",
    }
    qdrant.close.assert_called_once()

    qdrant.collection_exists.return_value = False
    assert client.get("/api/health").json()["qdrant"] == "collection_missing"
    qdrant.collection_exists.side_effect = ResponseHandlingException(OSError("offline"))
    assert client.get("/api/health").json()["qdrant"] == "unavailable"


def test_chat_defaults_and_citations_return_exact_passage(monkeypatch):
    question = " What is T3510? "
    passage = Passage.model_validate(HIT | {"source_id": "S1"})
    decision = RoutingDecision(
        route="TS_24_501", rationale="NAS timer", confidence=1, latency_ms=30
    )
    answer = {
        "question": question,
        "answer": "T3510 runs for 15 seconds [S1].",
        "routing": decision.model_dump() | {"source": "groq"},
        "specification_filter": "TS 24.501",
        "retrieval_mode": "hybrid",
        "insufficient_evidence": False,
        "citations": [passage.model_dump(exclude={"text"})],
        "context_tokens": 250,
        "context_sources": 1,
        "generation_api_requests": 1,
    }
    pipeline = Mock(return_value=(answer, [HIT], EvidenceContext("payload", {"S1": passage}, 250)))
    monkeypatch.setattr(cli, "ask_question", pipeline)

    response = client.post("/api/chat", json={"question": question})
    assert response.status_code == 200
    args = pipeline.call_args.args[0]
    assert (args.question, args.mode, args.route, args.rerank, args.specification) == (
        question,
        "hybrid",
        True,
        True,
        None,
    )
    assert (args.candidate_k, args.top_k) == (20, 5)
    result = response.json()
    assert result["selected_route"] == "TS_24_501"
    assert result["routing"]["rationale"] == "NAS timer"
    assert result["citations"] == [passage.model_dump()]
    assert result["results"][0]["chunk_id"] == passage.chunk_id
    assert result["results"][0]["reranker_score"] == 5.2


def test_search_propagates_research_settings_and_manual_filter_overrides_route(monkeypatch):
    groq = Mock(side_effect=AssertionError("Manual filtering should bypass Groq"))
    monkeypatch.setattr(cli, "route_question", groq)
    retrieve = Mock(return_value=[HIT])
    rerank = Mock(return_value=[HIT])
    monkeypatch.setattr(cli, "_retrieve", retrieve)
    monkeypatch.setattr(cli, "rerank", rerank)
    response = client.post(
        "/api/search",
        json={
            "question": "T3510?",
            "retrieval_mode": "bm25",
            "automatic_routing": True,
            "specification": "TS 24.501",
            "rerank": True,
            "candidate_k": 30,
            "top_k": 2,
        },
    )
    assert response.status_code == 200
    question, args, limit, spec = retrieve.call_args.args
    assert (question, args.mode, limit, spec) == ("T3510?", "bm25", 30, "TS 24.501")
    assert args.bm25_candidates == args.dense_candidates == 30
    assert rerank.call_args.args[:3] == ("T3510?", [HIT], 2)
    assert response.json()["routing"]["source"] == "manual"
    assert response.json()["selected_route"] == "TS_24_501"
    groq.assert_not_called()


def test_search_both_bypasses_classifier_and_reranker(monkeypatch):
    groq = Mock(side_effect=AssertionError("Automatic routing is off"))
    rerank = Mock(side_effect=AssertionError("Reranking is off"))
    monkeypatch.setattr(cli, "route_question", groq)
    monkeypatch.setattr(cli, "rerank", rerank)
    retrieve = Mock(return_value=[])
    monkeypatch.setattr(cli, "_retrieve", retrieve)
    response = client.post("/api/search", json={"question": "T3510", "rerank": False, "top_k": 6})
    assert response.status_code == 200
    assert response.json()["selected_route"] == "BOTH"
    assert "both" in response.json()["routing"]["rationale"]
    assert retrieve.call_args.args[2:] == (6, None)
    groq.assert_not_called()
    rerank.assert_not_called()


@pytest.mark.parametrize(
    "body",
    [
        {"question": "  "},
        {"question": "AMF", "top_k": 500},
        {"question": "AMF", "top_k": 10, "candidate_k": 3},
        {"question": "AMF", "specification": "secret-invalid-value"},
        {"question": "AMF", "secret-private-parameter": "secret-invalid-value"},
    ],
)
def test_invalid_requests_are_sanitized(body):
    response = client.post("/api/chat", json=body)
    assert response.status_code == 422
    assert response.json()["code"] == "invalid_request"
    assert "secret" not in response.text


@pytest.mark.parametrize(
    ("exception", "code"),
    [
        (ResponseHandlingException(OSError("private server address")), "qdrant_unavailable"),
        (api.CollectionConfigurationError("private collection name"), "collection_unavailable"),
        (api.GroqConfigurationError("private API key"), "groq_unconfigured"),
    ],
)
def test_api_errors_hide_internal_details(monkeypatch, exception, code):
    monkeypatch.setattr(cli, "ask_question", Mock(side_effect=exception))
    response = client.post("/api/chat", json={"question": "AMF?"})
    assert response.status_code == 503
    assert response.json()["code"] == code
    assert "private" not in response.text


def test_chat_preserves_rate_limit_fallback(monkeypatch):
    answer = {
        "question": "AMF?",
        "answer": "A grounded answer could not be produced from the retrieved evidence.",
        "routing": None,
        "specification_filter": None,
        "retrieval_mode": "hybrid",
        "insufficient_evidence": False,
        "fallback_used": True,
        "fallback_reason": "rate_limited",
        "citations": [],
        "context_tokens": 20,
        "context_sources": 1,
        "generation_api_requests": 1,
    }
    monkeypatch.setattr(
        cli, "ask_question", Mock(return_value=(answer, [], EvidenceContext(None, {}, 0)))
    )
    response = client.post("/api/chat", json={"question": "AMF?"})
    assert response.status_code == 200
    assert response.json()["fallback_reason"] == "rate_limited"
    assert response.json()["citations"] == []


def test_unexpected_errors_still_return_safe_json_with_cors(monkeypatch):
    monkeypatch.setattr(cli, "ask_question", Mock(side_effect=RuntimeError("private traceback")))
    response = client.post(
        "/api/chat", json={"question": "AMF?"}, headers={"Origin": "http://localhost:5173"}
    )
    assert response.status_code == 500
    assert response.json()["code"] == "pipeline_error"
    assert "private" not in response.text
    assert response.headers["access-control-allow-origin"] == "http://localhost:5173"
