"""Export missing chunks, encode them on Kaggle, and import the resulting vectors."""

import argparse
from collections import Counter
from collections.abc import Iterable, Iterator, Sequence
from contextlib import closing, contextmanager
from io import BytesIO
from itertools import islice
from os import environ
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import TYPE_CHECKING, Literal, TypeVar
from zipfile import ZIP_DEFLATED, BadZipFile, ZipFile

import numpy as np
from pydantic import BaseModel, TypeAdapter

from src.ingestion.schemas import Chunk

from .corpus import PROCESSED_DIR, read_chunks
from .embeddings import (
    EMBEDDING_SIGNATURE,
    MODEL_DIMENSION,
    embed,
    embedding_fingerprint,
    embedding_text,
    get_model,
)

if TYPE_CHECKING:
    from .vector_store import VectorStore

_CHUNKS = TypeAdapter(list[Chunk])
_PORTABLE_FILES = (
    "src/__init__.py",
    "src/ingestion/schemas.py",
    "src/retrieval/corpus.py",
    "src/retrieval/embeddings.py",
    "src/retrieval/vector_transfer.py",
)


class Entry(BaseModel):
    chunk_id: str
    fingerprint: str


class Manifest(BaseModel):
    format_version: Literal[1] = 1
    embedding_signature: str
    dimension: int
    entries: list[Entry]


T = TypeVar("T")


# Kaggle can use Python 3.11, which predates itertools.batched and generic functions.
def _batches(items: Iterable[T], size: int) -> Iterator[tuple[T, ...]]:  # noqa: UP047
    if size < 1:
        raise ValueError("Batch size must be positive.")
    iterator = iter(items)
    while batch := tuple(islice(iterator, size)):
        yield batch


def _entry(chunk: Chunk) -> Entry:
    return Entry(
        chunk_id=chunk.chunk_id,
        fingerprint=embedding_fingerprint(embedding_text(chunk.section_title, chunk.text)),
    )


def _validate_manifest(manifest: Manifest, chunks: Sequence[Chunk]) -> list[Chunk]:
    if manifest.embedding_signature != EMBEDDING_SIGNATURE or manifest.dimension != MODEL_DIMENSION:
        raise ValueError("Archive embedding signature or vector dimension is incompatible.")
    by_id = {chunk.chunk_id: chunk for chunk in chunks}
    seen = set()
    ordered = []
    for entry in manifest.entries:
        if entry.chunk_id in seen:
            raise ValueError(f"Duplicate archive chunk ID {entry.chunk_id!r}.")
        seen.add(entry.chunk_id)
        chunk = by_id.get(entry.chunk_id)
        if chunk is None or _entry(chunk) != entry:
            raise ValueError(f"Unknown or changed chunk {entry.chunk_id!r}. Export it again.")
        ordered.append(chunk)
    return ordered


def _validate_vectors(vectors: np.ndarray, count: int) -> None:
    if vectors.shape != (count, MODEL_DIMENSION) or vectors.dtype != np.float32:
        raise ValueError(f"Expected {count} rows of {MODEL_DIMENSION} float32 values.")
    if not np.isfinite(vectors).all() or not np.allclose(
        np.linalg.norm(vectors, axis=1), 1.0, atol=0.001, rtol=0.0
    ):
        raise ValueError("Archive must contain finite, unit-normalized vectors.")


@contextmanager
def _zip_output(path: Path) -> Iterator[ZipFile]:
    path.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=path.parent) as staging:
        temporary = Path(staging) / path.name
        with ZipFile(temporary, "w", compression=ZIP_DEFLATED) as archive:
            yield archive
        temporary.replace(path)


@contextmanager
def _open_store() -> Iterator["VectorStore"]:
    from dotenv import load_dotenv
    from qdrant_client import QdrantClient

    from .vector_store import VectorStore

    load_dotenv(Path(".env"), override=False)
    url = environ.get("QDRANT_URL", "http://127.0.0.1:6333")
    collection = environ.get("QDRANT_COLLECTION", "3gpp_5g_chunks")
    with closing(QdrantClient(url=url, timeout=30)) as client:
        store = VectorStore(client, collection, MODEL_DIMENSION)
        store.check_collection()
        yield store


def _existing(store: "VectorStore", entries: Sequence[Entry]) -> set[str]:
    from .vector_store import point_id

    fingerprints = {point_id(entry.chunk_id): entry.fingerprint for entry in entries}
    points = store.client.retrieve(
        store.collection,
        ids=list(fingerprints),
        with_payload=["embedding_signature", "embedding_fingerprint"],
        with_vectors=False,
    )
    return {
        str(point.id)
        for point in points
        if (payload := point.payload)
        and payload.get("embedding_signature") == EMBEDDING_SIGNATURE
        and payload.get("embedding_fingerprint") == fingerprints.get(str(point.id))
    }


def _missing(store: "VectorStore", chunks: Sequence[Chunk]) -> list[Chunk]:
    from .vector_store import point_id

    missing = []
    for batch in _batches(chunks, 128):
        found = _existing(store, [_entry(chunk) for chunk in batch])
        missing.extend(chunk for chunk in batch if point_id(chunk.chunk_id) not in found)
    return missing


def export_bundle(store: "VectorStore", chunks: list[Chunk], output: Path) -> int:
    pending = _missing(store, chunks)
    manifest = Manifest(
        embedding_signature=EMBEDDING_SIGNATURE,
        dimension=MODEL_DIMENSION,
        entries=[_entry(chunk) for chunk in pending],
    )
    root = Path(__file__).resolve().parents[2]
    with _zip_output(output) as archive:
        archive.writestr("manifest.json", manifest.model_dump_json())
        archive.writestr("chunks.json", _CHUNKS.dump_json(pending))
        for name in _PORTABLE_FILES:
            archive.write(root / name, name)
    return len(pending)


def encode_bundle(source: Path, output: Path, batch_size: int, require_gpu: bool = False) -> int:
    with ZipFile(source) as archive:
        manifest = Manifest.model_validate_json(archive.read("manifest.json"))
        chunks = _validate_manifest(manifest, _CHUNKS.validate_json(archive.read("chunks.json")))
    if require_gpu:
        import torch

        if not torch.cuda.is_available():
            raise ValueError(
                "CUDA is unavailable. Select a GPU accelerator before running this step."
            )

    vectors = np.empty((len(chunks), MODEL_DIMENSION), dtype=np.float32)
    if chunks:
        model = get_model()
        if model.get_embedding_dimension() != MODEL_DIMENSION:
            raise ValueError("Loaded model has an unexpected embedding dimension.")
        print(f"Encoding {len(chunks):,} chunks on {model.device}", flush=True)
        texts = [embedding_text(chunk.section_title, chunk.text) for chunk in chunks]
        positions = sorted(range(len(chunks)), key=lambda i: len(texts[i]))
        for step, batch in enumerate(_batches(positions, batch_size), start=1):
            encoded = np.asarray(
                embed([(chunks[i].chunk_id, texts[i]) for i in batch], batch_size), dtype=np.float32
            )
            _validate_vectors(encoded, len(batch))
            vectors[list(batch)] = encoded
            if step % 50 == 0:
                print(f"Encoded {step * batch_size:,} / {len(chunks):,}", flush=True)

    _validate_vectors(vectors, len(chunks))
    with _zip_output(output) as archive:
        archive.writestr("manifest.json", manifest.model_dump_json())
        with archive.open("vectors.npy", "w") as target:
            np.save(target, vectors, allow_pickle=False)
    return len(chunks)


def read_vectors(source: Path, chunks: list[Chunk]) -> tuple[Manifest, list[Chunk], np.ndarray]:
    with ZipFile(source) as archive:
        manifest = Manifest.model_validate_json(archive.read("manifest.json"))
        ordered = _validate_manifest(manifest, chunks)
        vectors = np.load(BytesIO(archive.read("vectors.npy")), allow_pickle=False)
    if not isinstance(vectors, np.ndarray):
        raise ValueError("Expected a NumPy vector array in the archive.")
    _validate_vectors(vectors, len(ordered))
    return manifest, ordered, vectors


def _import_vectors(
    store: "VectorStore", manifest: Manifest, chunks: list[Chunk], vectors: np.ndarray
) -> int:
    from qdrant_client.models import PointStruct

    from .vector_store import point_id, point_payload

    imported = 0
    rows = zip(manifest.entries, chunks, vectors, strict=True)
    for batch in _batches(rows, 128):
        existing = _existing(store, [entry for entry, _, _ in batch])
        points = [
            PointStruct(
                id=point_id(entry.chunk_id),
                vector=vector.tolist(),
                payload=point_payload(chunk, entry.fingerprint),
            )
            for entry, chunk, vector in batch
            if point_id(entry.chunk_id) not in existing
        ]
        if points:
            store.client.upsert(store.collection, points=points, wait=True)
            imported += len(points)
    return imported


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    export = commands.add_parser("export")
    export.add_argument("output", type=Path)
    export.add_argument("--specification", help="exact specification ID, e.g. 'TS 24.501'")
    encode = commands.add_parser("encode")
    encode.add_argument("source", type=Path)
    encode.add_argument("output", type=Path)
    encode.add_argument("--batch-size", type=int, default=4)
    encode.add_argument("--require-gpu", action="store_true")
    importer = commands.add_parser("import")
    importer.add_argument("source", type=Path)
    importer.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()

    try:
        if args.command == "encode":
            if args.batch_size < 1:
                raise ValueError("Batch size must be positive.")
            count = encode_bundle(args.source, args.output, args.batch_size, args.require_gpu)
            print(f"Saved {count:,} vectors to {args.output}")
            return

        chunks = read_chunks(sorted(PROCESSED_DIR.glob("*-chunks.json")))
        if args.command == "export":
            if args.specification is not None:
                chunks = [chunk for chunk in chunks if chunk.specification_id == args.specification]
                if not chunks:
                    raise ValueError(f"No processed chunks for {args.specification!r}.")
            with _open_store() as store:
                count = export_bundle(store, chunks, args.output)
            print(f"Exported {count:,} of {len(chunks):,} chunks to {args.output}")
            return

        manifest, ordered, vectors = read_vectors(args.source, chunks)
        print(f"Validated {len(ordered):,} vectors against the current corpus")
        if args.validate_only:
            return
        with _open_store() as store:
            count = _import_vectors(store, manifest, ordered, vectors)
            print(f"Imported {count:,} vectors. Skipped {len(ordered) - count:,} already saved.")
            editions = Counter((c.specification_id, c.release, c.version) for c in chunks)
            missing = Counter(
                (c.specification_id, c.release, c.version) for c in _missing(store, chunks)
            )
            for edition, total in sorted(editions.items()):
                label = f"{edition[0]} V{edition[2]}"
                print(f"{label} · {total - missing[edition]:,} / {total:,} current vectors")
            if missing:
                print(f"{sum(missing.values()):,} corpus vectors are still pending.")
    except (OSError, ValueError, RuntimeError, KeyError, BadZipFile) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
