"""Compare dense, BM25 and hybrid on the same questions without writing to Qdrant."""

import argparse
import json
from collections import Counter

from src.retrieval.bm25 import get_keyword_index
from src.retrieval.cli import open_vector_store
from src.retrieval.corpus import PROCESSED_DIR, read_chunks
from src.retrieval.hybrid import DEFAULT_CANDIDATES, DEFAULT_RRF_CONSTANT, fuse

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
    args = parser.parse_args()
    if args.top_k < 1:
        parser.error("--top-k must be positive")

    rows = read_chunks(sorted(PROCESSED_DIR.glob("*-chunks.json")))
    editions = Counter((c.specification_id, c.release, c.version) for c in rows)
    keyword_index = get_keyword_index()
    results = []
    limit = max(DEFAULT_CANDIDATES, args.top_k)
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
            hybrid = fuse(dense[:DEFAULT_CANDIDATES], bm25[:DEFAULT_CANDIDATES], args.top_k)
            results.append(
                {
                    "category": category,
                    "question": question,
                    "specification_filter": specification,
                    "results": {
                        mode: [{"rank": rank, **hit} for rank, hit in enumerate(hits, start=1)]
                        for mode, hits in (
                            ("dense", dense[: args.top_k]),
                            ("bm25", bm25[: args.top_k]),
                            ("hybrid", hybrid),
                        )
                    },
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
                "corpus_coverage": coverage,
                "questions": results,
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
