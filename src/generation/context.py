import json
from collections.abc import Sequence
from dataclasses import dataclass

import tiktoken

from src.ingestion.schemas import Specification


class SourceReference(Specification):
    source_id: str
    section_number: str | None
    section_title: str
    chunk_id: str


class Passage(SourceReference):
    text: str


@dataclass(frozen=True)
class EvidenceContext:
    payload: str | None
    sources: dict[str, Passage]
    token_count: int


def _serialize(question: str, sources: list[dict]) -> str:
    payload = json.dumps({"question": question, "sources": sources}, ensure_ascii=False)
    # Preserve the JSON value while escaping literal Harmony control-token prefixes.
    return payload.replace("<|", r"\u003c|")


def build_context(question: str, hits: Sequence[dict], max_tokens: int) -> EvidenceContext:
    """Fit whole passages into the evidence budget in retrieval order."""
    if max_tokens < 1:
        raise ValueError("The context token budget must be positive.")
    if not hits:
        return EvidenceContext(None, {}, 0)

    encoder = tiktoken.get_encoding("o200k_harmony")
    if len(encoder.encode_ordinary(_serialize(question, []))) >= max_tokens:
        return EvidenceContext(None, {}, 0)

    sources = {}
    texts = set()
    chunk_ids = set()
    serialized = []
    selected_payload = None
    selected_tokens = 0
    for hit in hits:
        normalized = " ".join(hit["text"].split())
        if not normalized or normalized in texts or hit["chunk_id"] in chunk_ids:
            continue
        source_id = f"S{len(serialized) + 1}"
        passage = Passage.model_validate(hit | {"source_id": source_id})
        entry = passage.model_dump(mode="json")
        payload = _serialize(question, [*serialized, entry])
        tokens = len(encoder.encode_ordinary(payload))
        if tokens > max_tokens:
            continue
        texts.add(normalized)
        chunk_ids.add(passage.chunk_id)
        sources[source_id] = passage
        serialized.append(entry)
        selected_payload, selected_tokens = payload, tokens

    return EvidenceContext(selected_payload, sources, selected_tokens)
