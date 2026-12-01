"""Frozen benchmark validation and section-level metrics."""

import hashlib
import json
from collections import Counter
from math import log2
from pathlib import Path
from statistics import mean, median
from typing import Any

from src.retrieval.router import ROUTE_SPECIFICATIONS

DATASET = Path(__file__).with_name("dataset")
COUNTS = {"ts_23_501": 10, "ts_24_501": 10, "transversal": 10, "out_of_corpus": 3}
ROUTES = {
    "ts_23_501": "TS_23_501",
    "ts_24_501": "TS_24_501",
    "transversal": "BOTH",
    "out_of_corpus": None,
}
REFUSAL = "I could not find this information in the documents"
CONFIGURATIONS = ("dense", "dense_reranked", "bm25", "bm25_reranked", "hybrid", "hybrid_reranked")
SECTION_FIELDS = ("specification_id", "version", "section_number", "section_title")
METRICS = (
    "candidate_recall@20",
    "recall@3",
    "recall@5",
    "recall@10",
    "mrr@5",
    "mrr@10",
    "ndcg@5",
    "ndcg@10",
    "precision@5",
    "precision@10",
)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def require(valid: bool, message: str) -> None:
    if not valid:
        raise ValueError(message)


def load_benchmark() -> tuple[list[dict], dict[str, dict], dict]:
    q_bytes = (DATASET / "questions-v1.json").read_bytes()
    g_bytes = (DATASET / "ground-truth-v1.json").read_bytes()
    fingerprint = {"questions_sha256": digest(q_bytes), "ground_truth_sha256": digest(g_bytes)}
    require(
        (fingerprint["questions_sha256"], fingerprint["ground_truth_sha256"])
        == (
            "eb337baf89d0566f504e7b45fe7a1b495eb55dbeaa5da63a428b34bbf3be6d88",
            "e4eab10cea5af4e51cdf0106e4e2c748c8407319ce03d1da4a3eddc68102f08f",
        ),
        "Benchmark files no longer match the frozen v1.0 fingerprints.",
    )
    qdoc, gold = json.loads(q_bytes), json.loads(g_bytes)
    require(
        all(d["benchmark_version"] == "1.0" and d["status"] == "frozen" for d in (qdoc, gold))
        and digest(q_bytes) == gold["questions_file_sha256"]
        and qdoc["corpus"] == gold["corpus"],
        "Frozen questions and ground truth are inconsistent.",
    )
    qrows, labels = qdoc["questions"], gold["questions"]
    require(
        len(qrows) == len(labels) == len({r["id"] for r in qrows}) == 33
        and Counter(r["category"] for r in qrows) == COUNTS
        and qdoc["category_counts"] == gold["category_counts"] == COUNTS,
        "Invalid question count, category distribution, or duplicate ID.",
    )
    chunks: dict[str, dict] = {}
    editions = Counter()
    for edition in gold["corpus"]:
        data = Path(edition["processed_chunks"]).read_bytes()
        require(digest(data) == edition["processed_chunks_sha256"], "Corpus fingerprint mismatch.")
        for chunk in json.loads(data):
            chunk_id = chunk["chunk_id"]
            key = tuple(chunk[k] for k in ("specification_id", "release", "version"))
            require(
                chunk_id not in chunks
                and key == tuple(edition[k] for k in ("specification_id", "release", "version")),
                f"Invalid corpus metadata for {chunk_id}.",
            )
            chunks[chunk_id] = chunk
            editions[key] += 1
    require(
        editions == {("TS 23.501", 18, "18.12.0"): 2033, ("TS 24.501", 18, "18.14.0"): 3987},
        "Corpus editions differ from v1.0.",
    )
    cases = []
    for question, label in zip(qrows, labels, strict=True):
        identifier = question["id"]
        route = ROUTES[question["category"]]
        require(
            identifier == label["id"]
            and question["category"] == label["category"]
            and bool(question["question"].strip())
            and label["expected_route"] == route
            and label["include_in_routing_accuracy"] is (route is not None),
            f"Invalid question or route on {identifier}.",
        )
        refs = label["references"]
        citations = label["expected_citations"]
        points = label["expected_answer_points"]
        judgments = label["relevance_judgments"]
        if route is None:
            require(
                label["expected_refusal"] == REFUSAL
                and all(label["abstention_scoring"].values())
                and not any((refs, citations, points, judgments, label["reference_answer"])),
                f"Invalid negative annotations for {identifier}.",
            )
        else:
            ids = {r["chunk_id"] for r in refs}
            require(
                refs
                and points
                and label["reference_answer"].strip()
                and ids == {r["chunk_id"] for r in citations}
                and ids == {i for p in points for i in p["supporting_chunk_ids"]}
                and ids == {r["chunk_id"] for r in judgments if r["grade"] == 2}
                and len(judgments) == len({r["chunk_id"] for r in judgments})
                and {r["grade"] for r in judgments} == {0, 1, 2}
                and all(r["chunk_id"] in chunks for r in judgments)
                and {r["specification_id"] for r in refs} == set(label["expected_specifications"])
                and {section_id(r) for r in label["supporting_sections"]}
                == {section_id(r) for r in refs},
                f"Incomplete evidence for {identifier}.",
            )
            for ref in refs:
                actual = chunks[ref["chunk_id"]]
                require(
                    all(
                        ref[k] == actual[k]
                        for k in (*SECTION_FIELDS, "release", "section_occurrence")
                    )
                    and ref["supporting_excerpts"]
                    and all(e in actual["text"] for e in ref["supporting_excerpts"]),
                    f"Invalid source metadata or excerpt on {identifier}.",
                )
            require(
                all(all(chunks[c["chunk_id"]][k] == v for k, v in c.items()) for c in citations),
                f"Invalid expected citation metadata on {identifier}.",
            )
        cases.append(question | label)
    return cases, chunks, fingerprint


def section_id(row: dict) -> tuple:
    return tuple(row[field] for field in SECTION_FIELDS)


def section_qrels(judgments: list[dict], chunks: dict) -> dict[tuple, int]:
    grades: dict[tuple, int] = {}
    for judgment in judgments:
        key = section_id(chunks[judgment["chunk_id"]])
        grades[key] = max(grades.get(key, 0), judgment["grade"])
    return grades


def annotate(hits: list[dict], grades: dict, judgments: dict) -> list[dict]:
    return [
        hit
        | {
            "rank": rank,
            "section_identity": list(section_id(hit)),
            "section_grade": grades.get(section_id(hit)),
            "chunk_grade": judgments.get(hit["chunk_id"]),
        }
        for rank, hit in enumerate(hits, 1)
    ]


def ranked_grades(hits: list[dict], grades: dict) -> list[int | None]:
    keys = dict.fromkeys(section_id(hit) for hit in hits)
    return [grades.get(key) for key in keys]


def retrieval_metrics(candidates: list[dict], hits: list[dict], grades: dict) -> dict:
    ranking = [g or 0 for g in ranked_grades(hits[:10], grades)]
    ideal = sorted(grades.values(), reverse=True)
    relevant = sum(g > 0 for g in ideal)

    def recall(rows: list) -> float:
        return sum((g or 0) > 0 for g in rows) / relevant if relevant else 0.0

    def dcg(rows: list[int]) -> float:
        return sum((2**g - 1) / log2(rank + 1) for rank, g in enumerate(rows, 1))

    result = {"candidate_recall@20": recall(ranked_grades(candidates[:20], grades))}
    for k in (3, 5, 10):
        result[f"recall@{k}"] = recall(ranking[:k])
    for k in (5, 10):
        head = ranking[:k]
        best = dcg(ideal[:k])
        result[f"mrr@{k}"] = next((1 / r for r, g in enumerate(head, 1) if g > 0), 0.0)
        result[f"ndcg@{k}"] = dcg(head) / best if best else 0.0
        result[f"precision@{k}"] = sum(g > 0 for g in head) / k
    return result


def macro(rows: list[dict], keys: tuple = METRICS) -> dict:
    return {"count": len(rows)} | {
        key: (mean(row["metrics"][key] for row in rows) if rows else None) for key in keys
    }


def classification(rows: list[dict]) -> dict:
    classes = list(ROUTE_SPECIFICATIONS)
    matrix = {gold: dict.fromkeys(classes, 0) for gold in classes}
    for row in rows:
        matrix[row["expected_route"]][row["decision"]["route"]] += 1
    per_class = {}
    for label in classes:
        tp = matrix[label][label]
        support = sum(matrix[label].values())
        predicted = sum(row[label] for row in matrix.values())
        p = tp / predicted if predicted else 0.0
        r = tp / support if support else 0.0
        per_class[label] = {
            "support": support,
            "precision": p,
            "recall": r,
            "f1": 2 * p * r / (p + r) if p + r else 0.0,
        }
    n = len(rows)
    fallback = sum(row["decision"]["fallback_used"] for row in rows)
    return {
        "count": n,
        "accuracy": sum(matrix[c][c] for c in classes) / n if n else None,
        "macro_f1": mean(row["f1"] for row in per_class.values()) if n else None,
        "fallback_count": fallback,
        "fallback_frequency": fallback / n if n else None,
        "per_class": per_class,
        "confusion_matrix": matrix,
    }


def timings(values: list[float]) -> dict[str, Any]:
    ordered = sorted(values)
    p95 = None
    if len(ordered) >= 5:
        position = (len(ordered) - 1) * 0.95
        low = int(position)
        p95 = ordered[low] + (ordered[low + 1] - ordered[low]) * (position - low)
    return {
        "count": len(values),
        "mean": mean(values) if values else None,
        "median": median(values) if values else None,
        "p95": p95,
    }
