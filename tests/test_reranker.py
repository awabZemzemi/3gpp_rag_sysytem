import json
import sys
from contextlib import nullcontext
from copy import deepcopy
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from evaluation import compare_retrieval
from src.retrieval import cli, reranker
from src.retrieval.reranker import RerankConfig, rerank


def hit(identifier: str) -> dict:
    return {
        "chunk_id": identifier,
        "text": f"Passage {identifier}",
        "section_title": f"Title {identifier}",
        "specification_id": "TS 24.501",
        "section_number": "8.2.6.1",
        "release": 18,
        "version": "18.14.0",
        "chunk_index": 1,
        "section_occurrence": 1,
        "score": 0.5,
        "dense_score": 0.82,
        "dense_rank": 1,
        "bm25_score": 10.0,
        "bm25_rank": 3,
    }


def test_rerank_scores_every_pair_and_retains_original_data(monkeypatch) -> None:
    candidates = [hit("a"), hit("b"), hit("c")]
    original = deepcopy(candidates)
    model = Mock()
    model.predict.return_value = [-2.0, 1.0, 1.0]
    monkeypatch.setattr(reranker, "_load_model", Mock(return_value=model))
    result = rerank("Original question?", candidates, 2, RerankConfig(batch_size=2))
    assert model.predict.call_args.args == (
        [("Original question?", f"Title {label}\n\nPassage {label}") for label in "abc"],
    )
    assert model.predict.call_args.kwargs["batch_size"] == 2
    assert model.predict.call_args.kwargs["activation_fn"](-2) == -2
    assert result == [
        original[1] | {"retrieval_rank": 2, "rerank_rank": 1, "reranker_score": 1.0},
        original[2] | {"retrieval_rank": 3, "rerank_rank": 2, "reranker_score": 1.0},
    ]
    assert candidates == original


def test_empty_pool_skips_the_model(monkeypatch) -> None:
    loader = Mock()
    monkeypatch.setattr(reranker, "_load_model", loader)
    assert rerank("Question", [], 5, RerankConfig()) == []
    loader.assert_not_called()


def test_model_is_reused_across_batch_settings(monkeypatch) -> None:
    factory = Mock()
    factory.return_value.predict.return_value = [0.1]
    monkeypatch.setitem(sys.modules, "sentence_transformers", SimpleNamespace(CrossEncoder=factory))
    reranker._load_model.cache_clear()
    try:
        for batch in (2, 8):
            rerank("Question", [hit("a")], 1, RerankConfig("test/model", 384, batch))
        factory.assert_called_once_with("test/model", max_length=384)
        assert [
            call.kwargs["batch_size"] for call in factory.return_value.predict.call_args_list
        ] == [
            2,
            8,
        ]
    finally:
        reranker._load_model.cache_clear()


@pytest.mark.parametrize("mode", ["dense", "bm25", "hybrid"])
def test_cli_reranks_only_returned_candidates_without_index_writes(
    monkeypatch, capsys, mode
) -> None:
    dense = Mock()
    keyword = Mock()
    dense.search.return_value = [hit("a"), hit("b")]
    keyword.search.return_value = [hit("a"), hit("c")]
    monkeypatch.setattr(cli, "open_vector_store", lambda: nullcontext(dense))
    monkeypatch.setattr(cli, "get_keyword_index", lambda: keyword)
    model = Mock()
    model.predict.return_value = [0.1, 0.9]
    monkeypatch.setattr(reranker, "_load_model", lambda *args: model)
    cli.run(
        "search",
        [
            "Question",
            "--mode",
            mode,
            "--rerank",
            "--candidate-k",
            "2",
            "--top-k",
            "1",
            "--specification",
            "TS 24.501",
        ],
    )
    (result,) = json.loads(capsys.readouterr().out)
    assert result["retrieval_rank"] == 2 and result["rerank_rank"] == 1
    for backend, mode_name in ((dense, "dense"), (keyword, "bm25")):
        if mode in {mode_name, "hybrid"}:
            limit = 20 if mode == "hybrid" else 2
            backend.search.assert_called_once_with("Question", limit, "TS 24.501")
            assert len(backend.mock_calls) == 1
        else:
            assert backend.mock_calls == []


def test_comparison_outputs_before_and_after_for_each_mode(monkeypatch, capsys) -> None:
    monkeypatch.setattr(sys, "argv", ["compare_retrieval", "--rerank", "--top-k", "1"])
    monkeypatch.setattr(compare_retrieval, "read_chunks", lambda paths: [])
    dense = Mock()
    bm25 = Mock()
    dense.search.return_value = [hit("a"), hit("b")]
    bm25.search.return_value = [hit("a"), hit("b")]
    model = Mock()
    model.predict.return_value = [-1.0, 2.0]
    monkeypatch.setattr(compare_retrieval, "open_vector_store", lambda: nullcontext(dense))
    monkeypatch.setattr(compare_retrieval, "get_keyword_index", lambda: bm25)
    monkeypatch.setattr(reranker, "_load_model", lambda *args: model)
    compare_retrieval.main()
    report = json.loads(capsys.readouterr().out)
    assert len(report["questions"]) == len(compare_retrieval.QUESTIONS)
    for question in report["questions"]:
        for mode in ("dense", "bm25", "hybrid"):
            (baseline,) = question["results"][mode]
            (reranked,) = question["results"][f"{mode}+rerank"]
            assert baseline["chunk_id"] == "a" and baseline["rank"] == 1
            assert reranked["chunk_id"] == "b" and reranked["retrieval_rank"] == 2
            assert reranked["rerank_rank"] == 1 and reranked["reranker_score"] == 2.0
