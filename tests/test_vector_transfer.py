from io import BytesIO
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock
from zipfile import ZipFile

import numpy as np
import pytest
from qdrant_client import QdrantClient, models

from src.ingestion.schemas import Chunk
from src.retrieval import vector_transfer as transfer
from src.retrieval.embeddings import EMBEDDING_SIGNATURE, MODEL_DIMENSION
from src.retrieval.vector_store import VectorStore, point_id, point_payload


def _chunk(identifier: str, text: str) -> Chunk:
    return Chunk(
        chunk_id=identifier,
        specification_id="TS 24.501",
        version="18.14.0",
        release=18,
        section_number="8.2.6.1",
        section_title="Registration request",
        section_occurrence=1,
        chunk_index=1,
        text=text,
    )


def _vector(position: int) -> np.ndarray:
    vector = np.zeros(MODEL_DIMENSION, dtype=np.float32)
    vector[position] = 1
    return vector


def test_transfer_round_trip_with_concurrent_local_save(tmp_path, monkeypatch) -> None:
    a = _chunk("a", "already stored")
    b = _chunk("b", "a longer candidate than the following chunk")
    c = _chunk("c", "short")
    chunks = [a, b, c]
    client = QdrantClient(":memory:")
    store = VectorStore(client, "transfer", MODEL_DIMENSION)
    store.check_collection(create=True)

    def save(chunk: Chunk, index: int) -> None:
        client.upsert(
            store.collection,
            [
                models.PointStruct(
                    id=point_id(chunk.chunk_id),
                    vector=_vector(index).tolist(),
                    payload=point_payload(chunk, transfer._entry(chunk).fingerprint),
                )
            ],
            wait=True,
        )

    save(a, 0)
    source = tmp_path / "kaggle-input.zip"
    result = tmp_path / "kaggle-vectors.zip"
    assert transfer.export_bundle(store, chunks, source) == 2
    with ZipFile(source) as archive:
        assert "src/retrieval/vector_transfer.py" in archive.namelist()
        assert "src/retrieval/vector_store.py" not in archive.namelist()
    monkeypatch.setattr(
        transfer,
        "get_model",
        lambda: SimpleNamespace(device="fixture", get_embedding_dimension=lambda: MODEL_DIMENSION),
    )
    encoder = Mock(
        side_effect=lambda inputs, _: [
            _vector({"b": 1, "c": 2}[identifier]) for identifier, _ in inputs
        ]
    )
    monkeypatch.setattr(transfer, "embed", encoder)
    assert transfer.encode_bundle(source, result, batch_size=1) == 2
    assert encoder.call_args_list[0].args[0] == [("c", "Registration request\n\nshort")]
    manifest, ordered, vectors = transfer.read_vectors(result, chunks)
    assert ordered == [b, c]
    np.testing.assert_array_equal(vectors, [_vector(1), _vector(2)])

    save(b, 3)
    assert transfer._import_vectors(store, manifest, ordered, vectors) == 1
    assert transfer._import_vectors(store, manifest, ordered, vectors) == 0
    assert transfer._missing(store, chunks) == []
    assert store.count("TS 24.501", 18, "18.14.0") == 3
    records = client.retrieve(store.collection, [point_id("b"), point_id("c")], with_vectors=True)
    by_id = {str(record.id): record for record in records}
    np.testing.assert_array_equal(by_id[point_id("b")].vector, _vector(3))
    assert by_id[point_id("c")].payload == point_payload(c, transfer._entry(c).fingerprint)
    client.close()


@pytest.mark.parametrize("problem", ["changed", "duplicate", "signature", "dimension", "norm"])
def test_import_rejects_invalid_archive_before_connecting(tmp_path: Path, monkeypatch, problem):
    chunk = _chunk("id", "local content")
    entry = transfer._entry(chunk)
    vectors = [_vector(0)]
    manifest = transfer.Manifest(
        embedding_signature=EMBEDDING_SIGNATURE,
        dimension=MODEL_DIMENSION,
        entries=[entry],
    )
    if problem == "changed":
        manifest.entries = [transfer._entry(_chunk("id", "old content"))]
    elif problem == "duplicate":
        manifest.entries.append(entry)
        vectors.append(_vector(1))
    elif problem == "signature":
        manifest.embedding_signature = "other model"
    elif problem == "dimension":
        vectors = [np.zeros(2, dtype=np.float32)]
    else:
        vectors = [np.zeros(MODEL_DIMENSION, dtype=np.float32)]
    data = BytesIO()
    np.save(data, vectors, allow_pickle=False)
    path = tmp_path / "vectors.zip"
    with ZipFile(path, "w") as archive:
        archive.writestr("manifest.json", manifest.model_dump_json())
        archive.writestr("vectors.npy", data.getvalue())

    database = Mock()
    monkeypatch.setattr(transfer, "read_chunks", lambda paths: [chunk])
    monkeypatch.setattr(transfer, "_open_store", database)
    monkeypatch.setattr("sys.argv", ["vector_transfer", "import", str(path)])
    with pytest.raises(SystemExit) as error:
        transfer.main()
    assert error.value.code == 2
    database.assert_not_called()
