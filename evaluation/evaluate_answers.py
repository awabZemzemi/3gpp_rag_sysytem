"""Run a small live evaluation and save the evidence needed for manual review."""

import argparse
import json
from pathlib import Path
from tempfile import NamedTemporaryFile

from src.groq_client import GROQ_MODEL
from src.retrieval.cli import ask_question
from src.retrieval.hybrid import DEFAULT_CANDIDATES, DEFAULT_RRF_CONSTANT

QUESTIONS = (
    ("amf", "What responsibilities does TS 23.501 clause 6.2.1 assign to the AMF?"),
    ("timer", "In TS 24.501 clause 10.2, what is the normal T3510 duration and what starts it?"),
    (
        "registration",
        "According to TS 24.501 clause 8.2.6.1, who sends and receives REGISTRATION REQUEST?",
    ),
    ("insufficient", "What IP address is assigned to the AMF in my private test deployment?"),
)


def _save(path: Path, report: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as file:
        temporary = Path(file.name)
        json.dump(report, file, ensure_ascii=False, indent=2)
        file.write("\n")
    temporary.replace(path)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path, default=Path("data/processed/answer-evaluation.json")
    )
    args = parser.parse_args()
    config = {
        "mode": "hybrid",
        "route": True,
        "rerank": False,
        "specification": None,
        "top_k": 5,
        "candidate_k": 20,
        "dense_candidates": DEFAULT_CANDIDATES,
        "bm25_candidates": DEFAULT_CANDIDATES,
        "rrf_constant": DEFAULT_RRF_CONSTANT,
        "context_tokens": 900,
        "max_generation_tokens": 512,
    }
    cases = []
    report = {"model": GROQ_MODEL, "configuration": config, "cases": cases}
    for identifier, question in QUESTIONS:
        answer, hits, context = ask_question(argparse.Namespace(question=question, **config))
        cases.append(
            {
                "id": identifier,
                "result": answer,
                "retrieved": hits,
                "evidence": [source.model_dump(mode="json") for source in context.sources.values()],
            }
        )
        _save(args.output, report)
        print(f"Saved {identifier} to {args.output}", flush=True)
        routed = answer["routing"] or {}
        if answer["fallback_reason"] in {
            "rate_limited",
            "authentication_error",
            "model_unavailable",
        } or (
            routed.get("fallback_reason")
            in {"rate_limited", "authentication_error", "model_unavailable"}
        ):
            break


if __name__ == "__main__":
    main()
