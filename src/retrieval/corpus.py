from collections.abc import Iterable
from pathlib import Path

from pydantic import TypeAdapter, ValidationError

from src.ingestion.schemas import Chunk

PROCESSED_DIR = Path("data/processed")
_chunk_list = TypeAdapter(list[Chunk])


def read_chunks(paths: Iterable[Path]) -> list[Chunk]:
    chunks = []
    seen = set()
    for path in paths:
        try:
            records = _chunk_list.validate_json(path.read_bytes())
        except ValidationError as exc:
            raise ValueError(f"Invalid chunk export {path}: {exc}") from exc
        for chunk in records:
            if chunk.chunk_id in seen:
                raise ValueError(f"Duplicate chunk ID {chunk.chunk_id!r} in {path}.")
            seen.add(chunk.chunk_id)
            chunks.append(chunk)
    if not chunks:
        raise ValueError("No chunks found. Run ingestion or supply processed chunk JSON files.")
    return chunks
