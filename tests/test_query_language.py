import json
from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import Mock

import httpx
import pytest
from groq import APITimeoutError

from src.api import SearchRequest
from src.retrieval import cli, query_language, vector_store

FRENCH = "Quelle est la durée de T3510 dans TS 24.501 pour REGISTRATION REQUEST et 5GMM ?"
ENGLISH = "What is the duration of T3510 in TS 24.501 for REGISTRATION REQUEST and 5GMM?"


@pytest.fixture
def translate(monkeypatch):
    client = Mock()
    monkeypatch.setattr(query_language, "get_groq_client", lambda: client)
    create = client.chat.completions.create
    create.return_value = SimpleNamespace(
        choices=[SimpleNamespace(message=SimpleNamespace(content=json.dumps({"query": ENGLISH})))]
    )
    return create


@pytest.mark.parametrize(
    ("question", "mode", "keyword_query"),
    [
        (ENGLISH, "hybrid", ENGLISH),
        (FRENCH, "hybrid", ENGLISH),
        (FRENCH, "bm25", ENGLISH),
        (FRENCH, "dense", None),
    ],
)
def test_retrieval_uses_the_original_dense_query_and_translates_only_bm25(
    monkeypatch, translate, question, mode, keyword_query
):
    original = f" {question} "
    client = Mock()
    client.query_points.return_value = SimpleNamespace(points=[])
    store = vector_store.VectorStore(client, "test", 1024)
    embed = Mock(return_value=[[0.1]])
    monkeypatch.setattr(vector_store, "embed", embed)
    monkeypatch.setattr(cli, "open_vector_store", lambda: nullcontext(store))
    index = Mock()
    index.search.return_value = [{"chunk_id": "timer", "score": 1.0}]
    monkeypatch.setattr(cli, "get_keyword_index", lambda: index)
    body = SearchRequest(
        question=original, retrieval_mode=mode, specification="TS 24.501", rerank=False
    )
    result = cli.retrieve_question(body.pipeline_args())
    assert result["question"] == original
    if mode == "bm25":
        embed.assert_not_called()
    else:
        embed.assert_called_once_with([("Question", original)], batch_size=1)
    if keyword_query is None:
        index.search.assert_not_called()
    else:
        query = original if question == ENGLISH else keyword_query
        index.search.assert_called_once_with(query, 20 if mode == "hybrid" else 5, "TS 24.501")
    if question == FRENCH and mode != "dense":
        translate.assert_called_once()
        assert translate.call_args.kwargs["messages"][-1]["content"] == original
    else:
        translate.assert_not_called()


@pytest.mark.parametrize(
    ("original", "changed"),
    [
        ("T3510", "t3510"),
        ("24.501", "24.502"),
        ("REGISTRATION REQUEST", "Registration Request"),
        ("5GMM", "5GSM"),
    ],
)
def test_rejects_translation_that_changes_a_technical_term(translate, caplog, original, changed):
    translate.return_value.choices[0].message.content = json.dumps(
        {"query": ENGLISH.replace(original, changed)}
    )
    assert query_language.translate_for_bm25(FRENCH) is None
    assert "identifier validation" in caplog.text


def test_translation_timeout_keeps_dense_and_original_keyword_search(
    monkeypatch, translate, caplog
):
    translate.side_effect = APITimeoutError(request=httpx.Request("POST", "https://api.groq.com"))
    store = Mock()
    store.search.return_value = [{"chunk_id": "dense", "score": 0.8}]
    monkeypatch.setattr(cli, "open_vector_store", lambda: nullcontext(store))
    index = Mock()
    index.search.return_value = []
    monkeypatch.setattr(cli, "get_keyword_index", lambda: index)
    args = SearchRequest(question=FRENCH, rerank=False).pipeline_args()
    result = cli.retrieve_question(args)
    store.search.assert_called_once_with(FRENCH, 20, None)
    index.search.assert_called_once_with(FRENCH, 20, None)
    assert result["results"][0]["dense_rank"] == 1
    assert "timeout" in caplog.text
