from __future__ import annotations

from hashlib import sha256
from threading import Lock
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from sentence_transformers import SentenceTransformer

MODEL_NAME = "BAAI/bge-m3"
MODEL_REVISION = "5617a9f61b028005a4858fdac845db406aefb181"
EMBEDDING_SIGNATURE = f"{MODEL_NAME}@{MODEL_REVISION}:title-text-v1"
MODEL_DIMENSION = 1024
DEFAULT_BATCH_SIZE = 8

_model: SentenceTransformer | None = None
_model_lock = Lock()


def embedding_text(section_title: str, text: str) -> str:
    return f"{section_title}\n\n{text}"


def embedding_fingerprint(text: str) -> str:
    return sha256(text.encode("utf-8")).hexdigest()


def get_model() -> SentenceTransformer:
    global _model
    with _model_lock:
        if _model is None:
            from sentence_transformers import SentenceTransformer

            _model = SentenceTransformer(MODEL_NAME, revision=MODEL_REVISION)
        return _model


def embed(inputs: list[tuple[str, str]], batch_size: int) -> list[list[float]]:
    """Encode identified inputs after checking that encoding would preserve the whole text."""
    model = get_model()
    texts = [text for _, text in inputs]
    token_ids = model.tokenizer(texts, truncation=False, verbose=False)["input_ids"]
    limit = model.max_seq_length
    for (reference, _), tokens in zip(inputs, token_ids, strict=True):
        if len(tokens) > limit:
            raise ValueError(f"{reference} has {len(tokens)} tokens. The model limit is {limit}.")

    vectors = model.encode(
        texts, batch_size=batch_size, normalize_embeddings=True, show_progress_bar=False
    )
    return vectors.tolist()
