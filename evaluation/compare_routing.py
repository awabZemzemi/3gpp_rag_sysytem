"""Compare the same retrieval mode before and after applying the Groq route."""

import argparse
import json
from collections import Counter
from contextlib import nullcontext
from pathlib import Path
from statistics import mean

from pydantic import BaseModel, TypeAdapter

from src.retrieval.bm25 import KeywordIndex, get_keyword_index
from src.retrieval.cli import open_vector_store
from src.retrieval.hybrid import DEFAULT_CANDIDATES, fuse
from src.retrieval.router import GROQ_MODEL, MIN_CONFIDENCE, Route, route_question
from src.retrieval.vector_store import VectorStore


class LabelledQuestion(BaseModel):
    id: str
    category: str
    question: str
    expected_route: Route
    expected_specifications: list[str]
    relevant_clauses: list[tuple[str, str]]
    label_note: str | None = None


def score_retrieval(case: LabelledQuestion, hits: list[dict]) -> dict:
    allowed = set(case.expected_specifications)
    expected_clauses = set(case.relevant_clauses)
    retrieved = {(hit["specification_id"], hit["section_number"]) for hit in hits}
    relevant_count = len(retrieved & expected_clauses)
    return {
        "specification_selection_correct": {hit["specification_id"] for hit in hits} == allowed
        if allowed
        else None,
        "irrelevant_cross_specification_hits": sum(
            hit["specification_id"] not in allowed for hit in hits
        )
        if allowed
        else None,
        "clause_precision_at_k": (relevant_count / len(retrieved) if retrieved else 0.0)
        if expected_clauses
        else None,
        "clause_recall_at_k": relevant_count / len(expected_clauses) if expected_clauses else None,
    }


def _retrieve(
    question: str,
    specification: str | None,
    mode: str,
    top_k: int,
    store: VectorStore | None,
    index: KeywordIndex | None,
) -> list[dict]:
    if mode == "dense":
        return store.search(question, top_k, specification)
    if mode == "bm25":
        return index.search(question, top_k, specification)
    return fuse(
        store.search(question, DEFAULT_CANDIDATES, specification),
        index.search(question, DEFAULT_CANDIDATES, specification),
        top_k,
    )


def _average(values) -> float | None:
    scores = [value for value in values if value is not None]
    return round(mean(scores), 4) if scores else None


def _retrieval_summary(rows: list[dict], kind: str) -> dict:
    scores = [row[kind]["metrics"] for row in rows]
    return {
        "specification_selection_accuracy": _average(
            score["specification_selection_correct"] for score in scores
        ),
        "irrelevant_cross_specification_hits": sum(
            score["irrelevant_cross_specification_hits"] or 0 for score in scores
        ),
        "mean_clause_precision_at_k": _average(score["clause_precision_at_k"] for score in scores),
        "mean_clause_recall_at_k": _average(score["clause_recall_at_k"] for score in scores),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("dense", "bm25", "hybrid"), default="hybrid")
    parser.add_argument("--top-k", type=int, default=5)
    args = parser.parse_args()
    if args.top_k < 1:
        parser.error("--top-k must be positive")

    path = Path(__file__).with_name("routing_questions.json")
    cases = TypeAdapter(list[LabelledQuestion]).validate_json(path.read_bytes())
    index = get_keyword_index() if args.mode != "dense" else None
    rows = []
    stop_reason = None
    with open_vector_store() if args.mode != "bm25" else nullcontext() as store:
        for case in cases:
            try:
                decision = route_question(case.question)
            except ValueError as exc:
                parser.error(str(exc))
            baseline = _retrieve(case.question, None, args.mode, args.top_k, store, index)
            routed = (
                baseline
                if decision.specification is None
                else _retrieve(
                    case.question, decision.specification, args.mode, args.top_k, store, index
                )
            )
            row = case.model_dump(mode="json") | {
                "routing": decision.model_dump(mode="json"),
                "route_correct": decision.route == case.expected_route,
                "specification_filter": decision.specification,
            }
            for kind, results in (("baseline", baseline), ("routed", routed)):
                row[kind] = {
                    "metrics": score_retrieval(case, results),
                    "results": [{"rank": rank, **hit} for rank, hit in enumerate(results, start=1)],
                }
            rows.append(row)
            if decision.fallback_reason in {
                "rate_limited",
                "authentication_error",
                "model_unavailable",
                "api_error",
            }:
                stop_reason = decision.fallback_reason
                break

    fallbacks = Counter(
        row["routing"]["fallback_reason"] for row in rows if row["routing"]["fallback_used"]
    )
    report = {
        "model": GROQ_MODEL,
        "minimum_confidence": MIN_CONFIDENCE,
        "retrieval_mode": args.mode,
        "top_k": args.top_k,
        "questions_evaluated": len(rows),
        "questions_total": len(cases),
        "stopped_reason": stop_reason,
        "routing_accuracy": _average(row["route_correct"] for row in rows),
        "model_route_accuracy": _average(
            row["routing"]["model_route"] == row["expected_route"]
            for row in rows
            if row["routing"]["model_route"] is not None
        ),
        "fallback_count": sum(fallbacks.values()),
        "fallback_frequency": _average(row["routing"]["fallback_used"] for row in rows),
        "fallback_reasons": dict(fallbacks),
        "mean_groq_latency_ms": _average(row["routing"]["latency_ms"] for row in rows),
        "api_requests_attempted": sum(row["routing"]["api_requests"] for row in rows),
        "baseline": _retrieval_summary(rows, "baseline"),
        "routed": _retrieval_summary(rows, "routed"),
        "questions": rows,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
