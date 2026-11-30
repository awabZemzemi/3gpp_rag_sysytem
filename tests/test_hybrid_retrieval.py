import json
from contextlib import nullcontext
from pathlib import Path
from unittest.mock import Mock

import pytest

from src.ingestion.schemas import Chunk
from src.retrieval import cli
from src.retrieval.bm25 import KeywordIndex, get_keyword_index, tokenize
from src.retrieval.hybrid import fuse


def chunk(identifier: str, text: str, spec: str = "TS 24.501", **metadata) -> Chunk:
    return Chunk.model_validate(
        {
            "chunk_id": identifier,
            "specification_id": spec,
            "release": 18,
            "version": "18.14.0" if spec == "TS 24.501" else "18.12.0",
            "section_number": None,
            "section_title": "",
            "section_occurrence": 1,
            "chunk_index": 1,
            "text": text,
        }
        | metadata
    )


def test_technical_terms_survive_case_whitespace_and_dash_variations() -> None:
    assert tokenize(
        "T3510, 5GMM‑REGISTERED, REGISTRATION REQUEST, 5.5.1.2.5a, annex D.5.1, cause value 22."
    ) == [
        "t3510",
        "5gmm-registered",
        "5gmm",
        "registered",
        "registration",
        "request",
        "5.5.1.2.5a",
        "annex",
        "d.5.1",
        "cause",
        "value",
        "#22",
    ]
    assert tokenize("# 22") == tokenize("#22") == ["#22"]
    assert tokenize("unrelated reference 22")[-1] == "22"


def test_bm25_indexes_title_section_and_content_with_match_only_results() -> None:
    index = KeywordIndex(
        [
            chunk(
                "a",
                "The UE starts T3510. T3510 is running.",
                section_title="Registration request",
                section_number="8.2.6.1",
            ),
            chunk("b", "Congestion handling. Cause #22.", section_title="Network congestion"),
            chunk("c", "Quality of service"),
        ]
    )
    for query in ("REGISTRATION REQUEST", "8.2.6.1", "t3510"):
        hits = index.search(query, 5)
        assert [hit["chunk_id"] for hit in hits] == ["a"]
        assert hits[0]["score"] > 0
        assert hits[0]["text"] == "The UE starts T3510. T3510 is running."
    assert [hit["chunk_id"] for hit in index.search("#22", 5)] == ["b"]
    for query in ("T9999", "the and of", ""):
        assert index.search(query, 5) == []
    assert KeywordIndex([]).search("t3510", 5) == []


def test_bm25_filters_before_top_k_and_preserves_zero_score_matches() -> None:
    index = KeywordIndex(
        [
            chunk("a", "T3510", spec="TS 23.501"),
            chunk("b", "T3510 expiry waits for a registration response"),
            chunk("c", "Session with no timer"),
        ]
    )
    assert [hit["chunk_id"] for hit in index.search("T3510", 1, "TS 24.501")] == ["b"]
    assert index.search("T3510", 2, "TS 25.501") == []
    tiny = KeywordIndex([chunk("a", "T3510"), chunk("b", "PDU")])
    assert [(hit["chunk_id"], hit["score"]) for hit in tiny.search("T3510", 2)] == [("a", 0.0)]


def test_keyword_index_is_loaded_once_per_process(tmp_path: Path) -> None:
    (tmp_path / "fixture-chunks.json").write_text(json.dumps([chunk("a", "T3510").model_dump()]))
    assert get_keyword_index(tmp_path) is get_keyword_index(tmp_path)


def test_rrf_deduplicates_ids_and_preserves_each_original_score_and_rank() -> None:
    a = chunk("a", "Registration").model_dump()
    b = chunk("b", "Timer").model_dump()
    c = chunk("c", "Cause").model_dump()
    dense = [a | {"score": 0.9}, b | {"score": 0.6}, b | {"score": 0.4}]
    bm25 = [b | {"score": 25}, c | {"score": 10}]
    hits = fuse(dense, bm25, 3, constant=10)
    assert [hit["chunk_id"] for hit in hits] == ["b", "a", "c"]
    assert hits[0] == b | {
        "score": pytest.approx(1 / 12 + 1 / 11),
        "dense_rank": 2,
        "dense_score": 0.6,
        "bm25_rank": 1,
        "bm25_score": 25,
    }
    assert hits[1]["score"] == pytest.approx(1 / 11) and hits[1]["bm25_rank"] is None
    assert hits[2]["score"] == pytest.approx(1 / 12) and hits[2]["dense_score"] is None
    assert fuse([], [], 5) == []
    assert fuse([], [c | {"score": 10}], 1)[0]["score"] == pytest.approx(1 / 61)
    assert fuse([b | {"score": 0.5}], [a | {"score": 4}], 1)[0]["chunk_id"] == "a"


def test_default_dense_and_keyword_modes_are_independent(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    result = chunk("a", "T3510").model_dump() | {"score": 0.7}
    dense = Mock()
    dense.search.return_value = [result]
    keyword = Mock()
    keyword.search.return_value = [result]
    open_store = Mock(return_value=nullcontext(dense))
    get_keyword = Mock(return_value=keyword)
    monkeypatch.setattr(cli, "open_vector_store", open_store)
    monkeypatch.setattr(cli, "get_keyword_index", get_keyword)
    cli.run("search", ["T3510"])
    dense.search.assert_called_once_with("T3510", 5, None)
    get_keyword.assert_not_called()
    assert json.loads(capsys.readouterr().out) == [result]
    open_store.reset_mock()
    cli.run("search", ["T3510", "--mode", "bm25", "--specification", "TS 24.501"])
    keyword.search.assert_called_once_with("T3510", 5, "TS 24.501")
    open_store.assert_not_called()


def test_hybrid_uses_both_candidate_limits_and_the_same_filter(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    result = chunk("a", "T3510").model_dump() | {"score": 0.7}
    dense = Mock()
    dense.search.return_value = [result]
    keyword = Mock()
    keyword.search.return_value = []
    monkeypatch.setattr(cli, "open_vector_store", lambda: nullcontext(dense))
    monkeypatch.setattr(cli, "get_keyword_index", lambda: keyword)
    cli.run(
        "search",
        [
            "T3510",
            "--mode",
            "hybrid",
            "--dense-candidates",
            "7",
            "--bm25-candidates",
            "9",
            "--rrf-constant",
            "10",
            "--top-k",
            "1",
            "--specification",
            "TS 24.501",
        ],
    )
    dense.search.assert_called_once_with("T3510", 7, "TS 24.501")
    keyword.search.assert_called_once_with("T3510", 9, "TS 24.501")
    assert json.loads(capsys.readouterr().out)[0]["score"] == pytest.approx(1 / 11)
