from collections.abc import Sequence
from dataclasses import dataclass
from functools import cache
from math import isfinite
from os import getenv
from pathlib import Path
from threading import Lock

from dotenv import load_dotenv

DEFAULT_CANDIDATE_K = 20
_model_lock = Lock()


@dataclass(frozen=True)
class RerankConfig:
    model_name: str = "BAAI/bge-reranker-v2-m3"
    max_length: int = 1024
    batch_size: int = 4

    def __post_init__(self) -> None:
        if not self.model_name.strip() or self.max_length < 1 or self.batch_size < 1:
            raise ValueError("Reranking requires a model name and positive length and batch size.")

    @classmethod
    def from_env(cls) -> "RerankConfig":
        load_dotenv(Path(".env"), override=False)
        return cls(
            model_name=getenv("RERANK_MODEL", cls.model_name),
            max_length=int(getenv("RERANK_MAX_LENGTH", str(cls.max_length))),
            batch_size=int(getenv("RERANK_BATCH_SIZE", str(cls.batch_size))),
        )


@cache
def _load_model(name: str, max_length: int):
    from sentence_transformers import CrossEncoder

    return CrossEncoder(name, max_length=max_length)


def rerank(
    question: str, candidates: Sequence[dict], top_k: int, config: RerankConfig
) -> list[dict]:
    if not candidates:
        return []
    with _model_lock:
        model = _load_model(config.model_name, config.max_length)

    pairs = [(question, f"{hit['section_title']}\n\n{hit['text']}") for hit in candidates]
    scores = model.predict(
        pairs,
        batch_size=config.batch_size,
        show_progress_bar=False,
        activation_fn=lambda logits: logits,
    )
    # Stable sorting retains retrieval order when logits tie.
    ranked = []
    for retrieval_rank, (hit, score) in enumerate(zip(candidates, scores, strict=True), start=1):
        if getattr(score, "ndim", 0) != 0 or not isfinite(score):
            raise ValueError("The reranker must return a finite scalar score for each pair.")
        ranked.append(hit | {"retrieval_rank": retrieval_rank, "reranker_score": float(score)})
    ranked.sort(key=lambda hit: hit["reranker_score"], reverse=True)
    return [hit | {"rerank_rank": rank} for rank, hit in enumerate(ranked[:top_k], start=1)]
