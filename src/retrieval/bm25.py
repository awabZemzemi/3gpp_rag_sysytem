import re
from collections import defaultdict
from collections.abc import Iterable
from functools import cache
from pathlib import Path
from unicodedata import normalize

from rank_bm25 import BM25Okapi

from src.ingestion.schemas import Chunk

from .corpus import PROCESSED_DIR, read_chunks

_DASHES = str.maketrans(dict.fromkeys("‐‑‒–—−", "-"))
_CAUSE = re.compile(r"\b(cause(?:\s+(?:value|code))?\s+)([0-9]+)\b(?!\.[0-9])")
_TOKEN = re.compile(r"(?:#\s*[0-9]+|[^\W_]+(?:[.-][^\W_]+)*)")
_STOP_WORDS = frozenset(
    "a an and are as at be by do does for from how in is it of on or that the to "
    "what when where which who why with".split()
)


def tokenize(text: str) -> list[str]:
    text = normalize("NFKC", text).casefold().translate(_DASHES)
    text = _CAUSE.sub(r"\1#\2", text)
    tokens = []
    for match in _TOKEN.finditer(text):
        word = match[0]
        if word.startswith("#"):
            tokens.append("#" + word[1:].strip())
        elif word not in _STOP_WORDS:
            tokens.append(word)
            if "-" in word:
                tokens.extend(
                    part
                    for part in word.split("-")
                    if any(c.isalpha() for c in part) and any(c.isdigit() for c in part)
                )
    return tokens


class KeywordIndex:
    def __init__(self, chunks: Iterable[Chunk]) -> None:
        self._chunks = []
        self._by_spec = defaultdict(list)
        tokenized = []
        for chunk in chunks:
            tokens = tokenize(f"{chunk.section_number or ''}\n{chunk.section_title}\n{chunk.text}")
            if tokens:
                self._by_spec[chunk.specification_id].append(len(self._chunks))
                self._chunks.append(chunk)
                tokenized.append(tokens)
        self._index = BM25Okapi(tokenized) if tokenized else None

    def search(self, question: str, top_k: int, specification: str | None = None) -> list[dict]:
        terms = set(tokenize(question))
        if not terms or self._index is None:
            return []
        scope = (
            range(len(self._chunks))
            if specification is None
            else self._by_spec.get(specification, [])
        )
        # Score alone cannot distinguish a no-match from a hit with zero IDF.
        candidates = [i for i in scope if not terms.isdisjoint(self._index.doc_freqs[i])]
        if not candidates:
            return []
        scores = self._index.get_batch_scores(sorted(terms), candidates)
        ranked = sorted(
            zip(candidates, scores, strict=True),
            key=lambda hit: (-hit[1], self._chunks[hit[0]].chunk_id),
        )
        return [
            self._chunks[i].model_dump(mode="json") | {"score": score}
            for i, score in ranked[:top_k]
        ]


@cache
def get_keyword_index(directory: Path = PROCESSED_DIR) -> KeywordIndex:
    return KeywordIndex(read_chunks(sorted(directory.glob("*-chunks.json"))))
