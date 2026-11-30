import sys
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from src.retrieval import embeddings


def test_model_is_loaded_once_with_the_pinned_revision(monkeypatch: pytest.MonkeyPatch) -> None:
    factory = Mock()
    monkeypatch.setattr(embeddings, "_model", None)
    monkeypatch.setitem(
        sys.modules, "sentence_transformers", SimpleNamespace(SentenceTransformer=factory)
    )
    assert embeddings.get_model() is embeddings.get_model() is factory.return_value
    factory.assert_called_once_with(embeddings.MODEL_NAME, revision=embeddings.MODEL_REVISION)


def test_embed_requests_normalized_vectors_and_configured_batches(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    model = Mock(max_seq_length=8)
    model.tokenizer.return_value = {"input_ids": [[1, 2], [1, 2, 3]]}
    model.encode.return_value.tolist.return_value = [[1.0, 0.0], [0.0, 1.0]]
    monkeypatch.setattr(embeddings, "get_model", lambda: model)
    assert embeddings.embed([("first", "text 1"), ("second", "text 2")], 2) == [
        [1.0, 0.0],
        [0.0, 1.0],
    ]
    model.tokenizer.assert_called_once_with(["text 1", "text 2"], truncation=False, verbose=False)
    model.encode.assert_called_once_with(
        ["text 1", "text 2"], batch_size=2, normalize_embeddings=True, show_progress_bar=False
    )


def test_oversized_chunk_reports_its_id_without_truncating(monkeypatch: pytest.MonkeyPatch) -> None:
    model = Mock(max_seq_length=2)
    model.tokenizer.return_value = {"input_ids": [[1, 2, 3]]}
    monkeypatch.setattr(embeddings, "get_model", lambda: model)
    with pytest.raises(ValueError, match="chunk-01 has 3 tokens"):
        embeddings.embed([("chunk-01", "long input")], 1)
    model.encode.assert_not_called()
