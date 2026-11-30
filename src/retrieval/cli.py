import argparse
import json
import os
import sys
from contextlib import closing
from pathlib import Path
from time import perf_counter

from dotenv import load_dotenv
from pydantic import TypeAdapter, ValidationError
from qdrant_client import QdrantClient
from qdrant_client.http.exceptions import ResponseHandlingException, UnexpectedResponse

from src.ingestion.schemas import Chunk

from .embeddings import DEFAULT_BATCH_SIZE, get_model
from .vector_store import VectorStore

_chunk_list = TypeAdapter(list[Chunk])


def _read_chunks(paths: list[Path]) -> dict[tuple[str, int, str], list[Chunk]]:
    groups: dict[tuple[str, int, str], list[Chunk]] = {}
    seen: set[str] = set()
    for path in paths:
        try:
            chunks = _chunk_list.validate_json(path.read_bytes())
        except ValidationError as exc:
            raise ValueError(f"Invalid chunk export {path}: {exc}") from exc
        for chunk in chunks:
            if chunk.chunk_id in seen:
                raise ValueError(f"Duplicate chunk ID {chunk.chunk_id!r} in {path}.")
            seen.add(chunk.chunk_id)
            groups.setdefault((chunk.specification_id, chunk.release, chunk.version), []).append(
                chunk
            )
    if not groups:
        raise ValueError("No chunks found. Run ingestion or supply processed chunk JSON files.")
    return groups


def _positive_int(value: str) -> int:
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return number


def run(command: str, argv: list[str]) -> None:
    parser = argparse.ArgumentParser(prog=f"{Path(sys.argv[0]).name} {command}")
    if command == "index":
        parser.add_argument("files", type=Path, nargs="*", help="processed chunk JSON files")
        parser.add_argument("--batch-size", type=_positive_int, default=DEFAULT_BATCH_SIZE)
    else:
        parser.add_argument("question")
        parser.add_argument("--top-k", type=_positive_int, default=5)
        parser.add_argument("--specification", help="exact specification ID, e.g. 'TS 24.501'")
    args = parser.parse_args(argv)

    try:
        start = perf_counter()
        if command == "index":
            paths = args.files or sorted(Path("data/processed").glob("*-chunks.json"))
            groups = _read_chunks(paths)
        else:
            question = args.question.strip()
            if not question:
                raise ValueError("Question must contain text.")
        load_dotenv(Path(".env"), override=False)
        url = os.environ.get("QDRANT_URL", "http://127.0.0.1:6333")
        collection = os.environ.get("QDRANT_COLLECTION", "3gpp_5g_chunks")
        with closing(QdrantClient(url=url, timeout=30)) as client:
            client.get_collections()
            model = get_model()
            dimension = model.get_embedding_dimension()
            if dimension is None or dimension < 1:
                raise ValueError("The embedding model did not report a vector dimension.")
            store = VectorStore(client, collection, dimension)
            store.check_collection(create=command == "index")
            if command == "index":
                print(f"Qdrant collection {collection} · {dimension} dimensions · {model.device}")
                for (specification, release, version), chunks in groups.items():
                    spec_start = perf_counter()
                    label = f"{specification} V{version} (Release {release})"
                    print(f"Indexing {label} · {len(chunks):,} input chunks", flush=True)
                    stats = store.index(chunks, args.batch_size)
                    total = store.count(specification, release, version)
                    print(
                        f"{label} · {total:,} indexed · {stats.embedded:,} embedded · "
                        f"{stats.metadata_updated:,} metadata updates · "
                        f"{stats.unchanged:,} unchanged "
                        f"· {perf_counter() - spec_start:.1f}s"
                    )
                print(f"Total command time: {perf_counter() - start:.1f}s")
            else:
                results = store.search(question, args.top_k, args.specification)
                print(json.dumps(results, ensure_ascii=False, indent=2))
    except (
        OSError,
        ValueError,
        RuntimeError,
        UnexpectedResponse,
        ResponseHandlingException,
    ) as exc:
        parser.error(str(exc))
