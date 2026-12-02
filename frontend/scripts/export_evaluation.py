"""Export the final Phase 9 snapshot for the read-only React dashboard."""

import argparse
import json
import re
from collections import Counter
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "evaluation" / "results-kaggle"
DESTINATION = ROOT / "frontend" / "src" / "data" / "evaluation.json"
MODES = ("dense", "bm25", "hybrid")
REVIEW_TITLE = "# Human review summary --- benchmark v1.0"
QUOTES = str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"'})
REVIEW_FIELDS = {
    "Correctness (0--2)": "correctness",
    "Faithfulness (claim, label, evidence)": "faithfulness",
    "Fully supported claims / total claims": "fully_supported",
    "Citation review (claim, citation, label, evidence)": "citations",
    "Identifier and metadata check": "validation",
    "Semantic abstention (outside-corpus cases)": "abstention",
    "Unsupported information or fabricated citations": "problems",
    "Reviewer comments": "comments",
}


def read(relative):
    return json.loads((RESULTS / relative).read_bytes())


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fenced(text):
    return re.search(r"(?ms)^\x60{3,}[^\n]*\n(.*?)\n\x60{3,}$", text).group(1)


def review_questions(source, human, generation):
    body, summary = source.split(REVIEW_TITLE, 1)
    parts = re.split(r"(?m)^## ([A-D]\d{2}) --- (.+)$", body)
    questions = []
    for identifier, question, section in zip(parts[1::3], parts[2::3], parts[3::3], strict=True):
        row = generation[identifier]
        metrics = human["cases"][identifier]
        headings = re.split(r"(?m)^### (.+)$", section)
        fields = dict(zip(headings[1::2], headings[2::2], strict=True))
        review = re.split(
            r"(?m)^-\s+(" + "|".join(map(re.escape, REVIEW_FIELDS)) + r"):",
            fields["Reviewer fields"],
        )
        notes = {
            REVIEW_FIELDS[label]: contents.strip()
            for label, contents in zip(review[1::2], review[2::2], strict=True)
        }
        score = re.match(r"\*\*([0-2]|N/A)\b", notes["correctness"]).group(1)
        score = None if score == "N/A" else int(score)
        answer = fenced(fields["Actual generated answer"])
        context = fenced(fields["Exact context sent to Groq"])
        require(
            question.translate(QUOTES) == row["question"].translate(QUOTES)
            and answer == row["answer"]["answer"]
            and context == row["actual_context_sent"]
            and score == metrics["correctness"]
            and metrics["category"] == row["category"],
            f"Reviewed content does not match the final snapshot for {identifier}.",
        )
        retrieved = [
            {"chunk_id": chunk_id, "text": text}
            for chunk_id, text in re.findall(
                r"(?ms)^-\s+Reranked \d+: `([^`]+)`\s*\n(\x60{3,}[^\n]*\n.*?\n\x60{3,}$)",
                fields["Retrieved passages"],
            )
        ]
        for passage in retrieved:
            passage["text"] = fenced(passage["text"])
        require(
            [hit["chunk_id"] for hit in row["final_hits"]] == [p["chunk_id"] for p in retrieved],
            f"Retrieved evidence does not match the review for {identifier}.",
        )
        questions.append(
            {
                "id": identifier,
                "question": question,
                "category": row["category"],
                "score": score,
                "reference": fields["Reference answer"].strip(),
                "answer": answer,
                "expected_citations": fields["Expected citations"].strip(),
                "evidence": retrieved,
                "context": json.loads(context)["sources"],
                "notes": notes,
                "validation_passed": row["citation_check"]["identifiers_and_metadata_valid"],
                "faithfulness_problem": any(
                    c["support"] != "supported" for c in metrics["faithfulness_claims"]
                ),
                "citation_problem": (
                    not row["citation_check"]["identifiers_and_metadata_valid"]
                    or any(c["support"] != "supported" for c in metrics["citation_review_entries"])
                ),
                "abstention": metrics["semantic_abstention"],
                "exact_refusal": row["exact_refusal"],
                "flagged_unsupported": metrics[
                    "flagged_unsupported_information_or_fabricated_citations"
                ],
                "fallback_reason": row["answer"]["fallback_reason"],
            }
        )
    require(
        {q["id"] for q in questions} == generation.keys() == human["cases"].keys()
        and len(questions) == human["reviewed_questions"],
        "Review IDs are incomplete or duplicated.",
    )
    answerable = [question for question in questions if question["score"] is not None]
    require(
        Counter(str(q["score"]) for q in answerable) == human["correctness"]["score_counts"],
        "Correctness counts differ from the review.",
    )
    for group in ("ts_23_501", "ts_24_501", "transversal", "overall"):
        scores = [q["score"] for q in answerable if group == "overall" or q["category"] == group]
        require(
            human["correctness"][group] == {"points": sum(scores), "maximum": 2 * len(scores)},
            f"Correctness total differs for {group}.",
        )
    require(
        human["semantic_abstention"]["passed"] == sum(q["abstention"] == "PASS" for q in questions)
        and human["semantic_abstention"]["total"] == len(questions) - len(answerable),
        "Abstention totals differ from the review.",
    )
    observations = (
        summary.split("## Main findings", 1)[1].split("## Recommended next actions", 1)[0].strip()
    )
    return questions, observations


def build():
    human = read("aggregated/human_review_metrics.json")
    source = (RESULTS / human["source"]).read_bytes()
    require(
        sha256(source).hexdigest() == human["source_sha256"], "Completed review checksum mismatch."
    )
    raw_generation = (RESULTS / "raw/generation.json").read_bytes()
    require(
        sha256(raw_generation).hexdigest() == human["generation_sha256"],
        "Generation checksum mismatch.",
    )
    generation = json.loads(raw_generation)["records"]
    questions, observations = review_questions(source.decode("utf-8"), human, generation)
    routing_rows = read("raw/routing.json")["records"]
    routing = read("aggregated/routing_metrics.json")
    retrieval = read("aggregated/retrieval_metrics.json")
    latency = read("aggregated/latency_metrics.json")
    run = read("run.json")
    return {
        "version": human["benchmark_version"],
        "source_directory": str(RESULTS.relative_to(ROOT)),
        "review_sha256": human["source_sha256"],
        "questions": questions,
        "human": {
            key: human[key] for key in ("reviewed_questions", "correctness", "semantic_abstention")
        },
        "review_findings": observations,
        "retrieval": retrieval,
        "routing": routing,
        "routing_cases": [
            {
                "id": identifier,
                "expected": row["expected_route"],
                "predicted": row["decision"]["route"],
                "rationale": row["decision"]["rationale"],
                "confidence": row["decision"]["confidence"],
            }
            for identifier, row in sorted(routing_rows.items())
        ],
        "generation_count": len(generation),
        "exact_refusals": sum(row["exact_refusal"] is True for row in generation.values()),
        "latency": latency,
        "cpu": next(
            session["hardware"]
            for session in reversed(run["sessions"])
            if session["stage"] == "generation"
        ),
        "configuration": run["configuration"],
        "reranker": run["kaggle_reranking"]["reranker"],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Verify the committed export is current."
    )
    args = parser.parse_args()
    data = build()
    retrieved, context = {}, {}
    for question in data["questions"]:
        identifier = question["id"]
        retrieved[identifier] = question.pop("evidence")
        context[identifier] = question.pop("context")
        question["retrieved_count"] = len(retrieved[identifier])
        question["context_count"] = len(context[identifier])
    movements = {}
    for mode in MODES:
        cases = data["retrieval"]["reranking"][mode].pop("questions")
        movements[mode] = {
            identifier: [
                {
                    key: value
                    for key, value in row.items()
                    if key not in ("section_grade", "movement")
                }
                for row in case["movements"]
            ]
            for identifier, case in cases.items()
        }
    for path, value in (
        (DESTINATION, data),
        (DESTINATION.with_name("evaluationRetrieved.json"), retrieved),
        (DESTINATION.with_name("evaluationContext.json"), context),
        (DESTINATION.with_name("evaluationMovements.json"), movements),
    ):
        contents = json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n"
        if args.check:
            require(path.read_text() == contents, f"Dashboard export is stale: {path.name}.")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(contents, encoding="utf-8")


if __name__ == "__main__":
    main()
