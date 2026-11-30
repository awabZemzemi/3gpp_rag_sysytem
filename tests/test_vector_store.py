import json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock
from uuid import UUID

import pytest
from qdrant_client import models

from src.ingestion.schemas import Chunk
from src.retrieval import cli, vector_store
from src.retrieval.vector_store import IndexStats, VectorStore, point_id


@pytest.fixture
def chunk() -> Chunk:
    return Chunk(
        specification_id="TS 24.501",
        release=18,
        version="18.14.0",
        section_number="8.2.6.1",
        section_title="Message definition",
        section_occurrence=1,
        chunk_id="ts-24.501-r18-v18.14.0-8.2.6.1-s1-c0001",
        chunk_index=1,
        text="REGISTRATION REQUEST format",
    )


def test_collection_uses_model_dimension_and_cosine() -> None:
    client = Mock()
    client.collection_exists.return_value = False
    collection = client.get_collection.return_value.config.params
    collection.vectors = models.VectorParams(size=2, distance=models.Distance.COSINE)
    VectorStore(client, "phase2", 2).check_collection(create=True)
    client.create_collection.assert_called_once_with(
        collection_name="phase2", vectors_config=collection.vectors
    )


def test_incompatible_collection_is_left_intact() -> None:
    client = Mock()
    client.collection_exists.return_value = True
    client.get_collection.return_value.config.params.vectors = models.VectorParams(
        size=2, distance=models.Distance.DOT
    )
    with pytest.raises(ValueError, match="unnamed cosine vector"):
        VectorStore(client, "phase2", 2).check_collection(create=True)
    client.delete_collection.assert_not_called()
    client.create_collection.assert_not_called()


def test_index_reuses_point_ids_and_skips_embeddings_on_retry_or_metadata_change(
    monkeypatch: pytest.MonkeyPatch,
    chunk: Chunk,
) -> None:
    client = Mock()
    client.retrieve.return_value = []
    encoder = Mock(return_value=[[1.0, 0.0]])
    monkeypatch.setattr(vector_store, "embed", encoder)
    store = VectorStore(client, "phase2", 2)
    assert store.index([chunk], 8) == IndexStats(embedded=1)
    encoder.assert_called_once_with([(chunk.chunk_id, f"{chunk.section_title}\n\n{chunk.text}")], 8)
    point = client.upsert.call_args.kwargs["points"][0]
    assert point.id == point_id(chunk.chunk_id)
    assert UUID(point.id).version == 5
    assert chunk.model_dump().items() <= point.payload.items()
    client.retrieve.return_value = [point]
    encoder.reset_mock()
    assert store.index([chunk], 8) == IndexStats(unchanged=1)
    assert store.index([chunk.model_copy(update={"chunk_index": 2})], 8) == IndexStats(
        metadata_updated=1
    )
    assert client.set_payload.call_args.kwargs["points"] == [point.id]
    encoder.assert_not_called()

    changed = chunk.model_copy(update={"text": "updated registration request"})
    assert store.index([changed], 8) == IndexStats(embedded=1)
    assert client.upsert.call_args.kwargs["points"][0].id == point.id
    client.delete.assert_not_called()


def test_index_embeds_no_more_than_the_configured_batch_size(
    monkeypatch: pytest.MonkeyPatch,
    chunk: Chunk,
) -> None:
    client = Mock()
    client.retrieve.return_value = []
    encoder = Mock(side_effect=lambda inputs, batch_size: [[0.0, 1.0] for _ in inputs])
    monkeypatch.setattr(vector_store, "embed", encoder)
    chunks = [chunk.model_copy(update={"chunk_id": str(index)}) for index in range(5)]
    assert VectorStore(client, "phase2", 2).index(chunks, 2).embedded == 5
    assert [len(call.args[0]) for call in encoder.call_args_list] == [2, 2, 1]


def test_search_returns_original_chunk_and_applies_optional_filter(
    monkeypatch: pytest.MonkeyPatch,
    chunk: Chunk,
) -> None:
    client = Mock()
    client.query_points.return_value = SimpleNamespace(
        points=[SimpleNamespace(payload=chunk.model_dump(), score=0.82)]
    )
    encoder = Mock(return_value=[[1.0, 0.0]])
    monkeypatch.setattr(vector_store, "embed", encoder)
    store = VectorStore(client, "phase2", 2)
    assert store.search("What is registration?", 3, "TS 24.501") == [
        chunk.model_dump() | {"score": 0.82}
    ]
    kwargs = client.query_points.call_args.kwargs
    assert kwargs["limit"] == 3
    assert {field.key: field.match.value for field in kwargs["query_filter"].must} == {
        "specification_id": "TS 24.501",
        "embedding_signature": vector_store.EMBEDDING_SIGNATURE,
    }
    encoder.assert_called_once_with([("Question", "What is registration?")], batch_size=1)
    store.search("What is registration?", 5)
    assert len(client.query_points.call_args.kwargs["query_filter"].must) == 1


def test_cli_rejects_duplicate_chunk_ids_before_opening_qdrant(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    chunk: Chunk,
) -> None:
    client = Mock()
    monkeypatch.setattr(cli, "QdrantClient", client)
    path = tmp_path / "chunks.json"
    path.write_text(json.dumps([chunk.model_dump(), chunk.model_dump()]), encoding="utf-8")
    with pytest.raises(SystemExit) as error:
        cli.run("index", [str(path)])
    assert error.value.code == 2
    client.assert_not_called()
