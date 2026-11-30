from collections.abc import Sequence

DEFAULT_CANDIDATES = 20
DEFAULT_RRF_CONSTANT = 60


def fuse(
    dense: Sequence[dict], bm25: Sequence[dict], top_k: int, constant: int = DEFAULT_RRF_CONSTANT
) -> list[dict]:
    """Combine candidate ranks and retain the best occurrence from each retrieval method."""
    by_id = {}
    for method, hits in (("bm25", bm25), ("dense", dense)):
        for rank, hit in enumerate(hits, start=1):
            identifier = hit["chunk_id"]
            if identifier not in by_id:
                by_id[identifier] = hit | {
                    "score": 0.0,
                    "dense_score": None,
                    "dense_rank": None,
                    "bm25_score": None,
                    "bm25_rank": None,
                }
            fused = by_id[identifier]
            if fused[f"{method}_rank"] is None:
                fused[f"{method}_rank"] = rank
                fused[f"{method}_score"] = hit["score"]
                fused["score"] += 1 / (constant + rank)
    return sorted(by_id.values(), key=lambda hit: (-hit["score"], hit["chunk_id"]))[:top_k]
