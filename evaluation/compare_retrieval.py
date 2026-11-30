"""Compare retrieval modes with optional reranking on the same six questions."""

import argparse
import json
from collections import Counter
from dataclasses import asdict

from src.retrieval.bm25 import get_keyword_index
from src.retrieval.cli import open_vector_store
from src.retrieval.corpus import PROCESSED_DIR, read_chunks
from src.retrieval.hybrid import DEFAULT_CANDIDATES, DEFAULT_RRF_CONSTANT, fuse
from src.retrieval.reranker import DEFAULT_CANDIDATE_K, RerankConfig, rerank

QUESTIONS = (
    ("concept", "What does the Access and Mobility Management Function do in the 5G core?", None),
    ("message", "What information elements are in the 5GS REGISTRATION REQUEST?", None),
    ("clause", "8.2.6.1", "TS 24.501"),
    ("timer", "T3510", "TS 24.501"),
    ("cause", "5GMM cause #22", "TS 24.501"),
    ("cross-specification", "How is S-NSSAI used for network slicing and NAS registration?", None),
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--rerank", action="store_true")
    parser.add_argument("--candidate-k", type=int, default=DEFAULT_CANDIDATE_K)
    args = parser.parse_args()
    if args.top_k < 1:
        parser.error("--top-k must be positive")
    if args.rerank and args.candidate_k < args.top_k:
        parser.error("--candidate-k must be at least --top-k when reranking")
    config = RerankConfig.from_env() if args.rerank else None

    rows = read_chunks(sorted(PROCESSED_DIR.glob("*-chunks.json")))
    editions = Counter((c.specification_id, c.release, c.version) for c in rows)
    keyword_index = get_keyword_index()
    results = []
    pool_size = args.candidate_k if args.rerank else args.top_k
    limit = max(DEFAULT_CANDIDATES, pool_size)
    with open_vector_store() as store:
        coverage = [
            {
                "specification_id": specification,
                "release": release,
                "version": version,
                "processed_chunks": total,
                "dense_points_before": store.count(specification, release, version),
            }
            for (specification, release, version), total in sorted(editions.items())
        ]
        for category, question, specification in QUESTIONS:
            dense = store.search(question, limit, specification)
            bm25 = keyword_index.search(question, limit, specification)
            hybrid = fuse(dense[:DEFAULT_CANDIDATES], bm25[:DEFAULT_CANDIDATES], pool_size)
            rankings = {}
            for mode, hits in (("dense", dense), ("bm25", bm25), ("hybrid", hybrid)):
                rankings[mode] = [
                    {"rank": rank, **hit} for rank, hit in enumerate(hits[: args.top_k], start=1)
                ]
                if config is not None:
                    rankings[f"{mode}+rerank"] = rerank(
                        question, hits[:pool_size], args.top_k, config
                    )
            results.append(
                {
                    "category": category,
                    "question": question,
                    "specification_filter": specification,
                    "results": rankings,
                }
            )
        for edition in coverage:
            edition["dense_points_after"] = store.count(
                edition["specification_id"], edition["release"], edition["version"]
            )
    print(
        json.dumps(
            {
                "top_k": args.top_k,
                "candidates_per_method": DEFAULT_CANDIDATES,
                "rrf_constant": DEFAULT_RRF_CONSTANT,
                "reranking": asdict(config) | {"candidate_k": pool_size} if config else None,
                "corpus_coverage": coverage,
                "questions": results,
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
