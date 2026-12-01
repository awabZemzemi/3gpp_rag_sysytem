"""Derive Phase 9 review materials and charts from checkpointed experiment outputs."""

import csv
import json
import re
from collections import Counter, defaultdict
from math import isclose
from shlex import quote
from statistics import mean

from evaluation.benchmark_metrics import (
    CONFIGURATIONS,
    COUNTS,
    METRICS,
    classification,
    digest,
    macro,
    require,
    retrieval_metrics,
    section_qrels,
    timings,
)
from evaluation.run_benchmark import now, save_json

ROUTING_METRICS = ("recall@5", "recall@10", "mrr@5")
SCOPES = ("no_routing", "oracle", "automatic")


def verify_outputs(run, cases, chunks):
    by_id = {case["id"]: case for case in cases}
    eligible = {case["id"] for case in cases if case["include_in_routing_accuracy"]}
    for name, result in run.data.items():
        allowed = set(by_id) if name == "generation" else eligible
        require(set(result["records"]) <= allowed, f"Unexpected question in {name}.")
        for identifier, row in result["records"].items():
            case = by_id[identifier]
            require(
                row["id"] == identifier and row["question"] == case["question"],
                f"Checkpoint question mismatch in {name}/{identifier}.",
            )
            if name in CONFIGURATIONS:
                grades = section_qrels(case["relevance_judgments"], chunks)
                expected = retrieval_metrics(row["candidates"], row["hits"], grades)
                require(expected == row["metrics"], f"Ranking disagrees in {name}/{identifier}.")
            elif name == "routing":
                require(
                    row["expected_route"] == case["expected_route"],
                    f"Expected route mismatch in {identifier}.",
                )
                grades = section_qrels(case["relevance_judgments"], chunks)
                for comparison in row.get("retrieval_comparison", {}).values():
                    require(
                        comparison["metrics"]
                        == retrieval_metrics(comparison["candidates"], comparison["hits"], grades),
                        f"Routing comparison disagrees with ranking in {identifier}.",
                    )
            else:
                expected = row["answer"]["answer"] == case.get("expected_refusal")
                require(
                    row["exact_refusal"] == (None if identifier in eligible else expected),
                    f"Refusal mismatch in {identifier}.",
                )


def reranking_impact(before, after):
    rows = {}
    for identifier in before.keys() & after.keys():
        base, reranked = before[identifier], after[identifier]
        delta = reranked["metrics"]["ndcg@5"] - base["metrics"]["ndcg@5"]
        quality = (
            "unchanged"
            if isclose(delta, 0, abs_tol=1e-12)
            else ("improved" if delta > 0 else "reduced")
        )
        old_first = base["metrics"]["mrr@10"]
        new_first = reranked["metrics"]["mrr@10"]
        moved = {
            hit["chunk_id"]: hit for hit in reranked.get("reranked_candidates", reranked["hits"])
        }
        movements = []
        for old in base["candidates"]:
            new = moved.get(old["chunk_id"])
            rank = new["rank"] if new else None
            movements.append(
                {
                    "chunk_id": old["chunk_id"],
                    "section": old["section_identity"],
                    "section_grade": old["section_grade"],
                    "old_rank": old["rank"],
                    "new_rank": rank,
                    "retrieval_score": old["score"],
                    "reranker_score": new["reranker_score"] if new else None,
                    "movement": (
                        "rank_unavailable"
                        if rank is None
                        else "up"
                        if rank < old["rank"]
                        else "down"
                        if rank > old["rank"]
                        else "same"
                    ),
                }
            )
        rows[identifier] = {
            "delta_ndcg@5": delta,
            "outcome": quality,
            "first_relevant_improved": new_first > old_first,
            "first_relevant_before": round(1 / old_first) if old_first else None,
            "first_relevant_after": round(1 / new_first) if new_first else None,
            "movements": movements,
        }
    return {
        "count": len(rows),
        "outcomes": dict(Counter(row["outcome"] for row in rows.values())),
        "mean_delta_ndcg@5": mean(r["delta_ndcg@5"] for r in rows.values()) if rows else None,
        "questions": dict(sorted(rows.items())),
    }


def aggregate(run):
    retrieval = {}
    for mode in CONFIGURATIONS:
        rows = list(run.data[mode]["records"].values())
        retrieval[mode] = {
            "overall": macro(rows),
            "categories": {
                category: macro([row for row in rows if row["category"] == category])
                for category in COUNTS
                if category != "out_of_corpus"
            },
        }
    impact = {
        mode: reranking_impact(run.data[mode]["records"], run.data[mode + "_reranked"]["records"])
        for mode in ("dense", "bm25", "hybrid")
    }
    routed = list(run.data["routing"]["records"].values())
    matched = [
        r["retrieval_comparison"]
        for r in routed
        if set(r.get("retrieval_comparison", {})) == set(SCOPES)
    ]
    routings = {
        "classification": classification(routed),
        "retrieval_comparison": {
            name: macro([r[name] for r in matched], ROUTING_METRICS) for name in SCOPES
        },
    }
    latency = {}
    warmth_measures = defaultdict(list)
    for name, checkpoint in run.data.items():
        measurements = defaultdict(list)
        for row in checkpoint["records"].values():
            calls = row.get("provider_calls", [])
            if any(call.get("resumed") for call in calls):
                continue
            waits = sum(call.get("pacing_wait_ms", 0) for call in calls)
            for key, value in row["timings_ms"].items():
                if key == "routing_ms":
                    value -= sum(
                        call["pacing_wait_ms"] for call in calls if call["kind"] == "routing"
                    )
                elif key == "total_ms":
                    value -= waits
                measurements[key].append(max(value, 0))
                warmth = row.get("model_warmth")
                if warmth and key == "rerank_ms":
                    condition = "warm" if warmth["reranker_loaded"] else "cold"
                    warmth_measures[f"{name}.rerank.{condition}"].append(value)
            if calls:
                measurements["provider_pacing_ms"].append(waits)
        latency[name] = {key: timings(values) for key, values in measurements.items()}
    comparisons = defaultdict(list)
    for item in routed:
        for scope, variant in item.get("retrieval_comparison", {}).items():
            if "reused_from" not in variant:
                for key, value in variant["timings_ms"].items():
                    comparisons[f"{scope}.{key}"].append(value)
    latency["routing_comparison_new_requests"] = {
        key: timings(values) for key, values in comparisons.items()
    }
    latency["warmth"] = {key: timings(values) for key, values in warmth_measures.items()}
    kaggle = run.manifest.get("kaggle_reranking")
    if kaggle:
        latency["kaggle_reranking_batch"] = {"unique_pairs": kaggle["unique_pairs"]} | kaggle[
            "runtime"
        ]
    return {"configurations": retrieval, "reranking": impact}, routings, latency


def fenced(value):
    return "\n````text\n" + value + "\n````\n"


def review_file(run, cases):
    rows = run.data["generation"]["records"]
    path = run.output / "manual_review.md"
    notes = {}
    if path.exists():
        entries = re.split(r"(?m)^## ([A-D]\d{2}) — ", path.read_text())[1:]
        for identifier, body in zip(entries[::2], entries[1::2], strict=True):
            if "### Reviewer fields\n" in body:
                notes[identifier] = body.split("### Reviewer fields\n", 1)[1].strip()
    sections = [
        "# Human review — benchmark v1.0",
        "Correctness: 0 incorrect, 1 partly correct, 2 correct and sufficiently complete.",
        "Faithfulness: list factual claims and mark each supported, partially supported, or "
        "unsupported. Record the excerpt for each claim, then calculate its fully supported share.",
        "Citations: judge each citation–claim link as supported, partially supported, "
        "or unsupported. Identifier and metadata checks are reported separately.",
        "For outside-corpus cases, record semantic abstention, unsupported claims and fabricated "
        "citations. Exact refusal wording is reported separately.",
    ]
    for case in cases:
        row = rows.get(case["id"])
        sections += [
            f"## {case['id']} — {case['question']}",
            f"Category: `{case['category']}`",
            "### Reference answer",
            case["reference_answer"] or case["expected_refusal"],
            "### Expected answer points",
            "\n".join(
                f"- {p['point']} (`{'\x60, \x60'.join(p['supporting_chunk_ids'])}`)"
                for p in case["expected_answer_points"]
            )
            or "Outside the corpus. " + case.get("absence_reason", ""),
            "### Expected citations",
            "\n".join(
                f"- {c['specification_id']} V{c['version']} §{c['section_number']} "
                f"{c['section_title']} (`{c['chunk_id']}`)"
                for c in case["expected_citations"]
            )
            or "_None expected._",
            "### Actual generated answer",
        ]
        if row:
            sections += [
                fenced(row["answer"]["answer"]),
                f"- Exact refusal: {row['exact_refusal']}"
                if row["exact_refusal"] is not None
                else "",
                "- Identifier and metadata check: "
                f"{row['citation_check']['identifiers_and_metadata_valid']}",
                "### Retrieved passages",
                f"{len(row['candidates'])} original candidates are in "
                f"[raw generation](raw/generation.json), record `{case['id']}`.",
                *(
                    f"- Reranked {i}: `{hit['chunk_id']}`" + fenced(hit["text"])
                    for i, hit in enumerate(row["final_hits"], 1)
                ),
                "### Exact context sent to Groq",
                fenced(row["actual_context_sent"])
                if row["actual_context_sent"]
                else "_The generation endpoint received no evidence in this case._",
                "### Generated citations and resolved passages",
            ]
            citations = row["answer"]["citations"]
            sections.extend(
                f"- `[{c['source_id']}]` {c['specification_id']} V{c['version']} "
                f"§{c['section_number']} {c['section_title']} (`{c['chunk_id']}`)"
                + fenced(row["context_sources"][c["source_id"]]["text"])
                for c in citations
            )
            if not citations:
                sections.append("_No citations returned._")
        else:
            sections.extend(
                [
                    "_Generation pending._",
                    "### Retrieved passages",
                    "_Pending._",
                    "### Exact context sent to Groq",
                    "_Pending._",
                    "### Generated citations and resolved passages",
                    "_Pending._",
                ]
            )
        sections += ["### Reviewer fields"]
        sections.extend(
            [notes[case["id"]]]
            if case["id"] in notes
            else [
                "- Correctness (0–2):",
                "- Faithfulness (claim, label, evidence):",
                "- Fully supported claims / total claims:",
                "- Citation review (claim, citation, label, evidence):",
                "- Semantic abstention (outside-corpus cases):",
                "- Unsupported information or fabricated citations (outside-corpus cases):",
                "- Reviewer comments:",
            ]
        )
    path.write_text("\n\n".join(filter(None, sections)) + "\n")


def human_review_section(run):
    path = run.output / "aggregated" / "human_review_metrics.json"
    if not path.exists():
        return []
    review = json.loads(path.read_text(encoding="utf-8"))
    generation = (run.output / "raw" / "generation.json").read_bytes()
    require(review["generation_sha256"] == digest(generation), "Human review generation mismatch.")
    correctness = review["correctness"]
    outcomes = correctness["score_counts"]
    claims = review["faithfulness"]
    citations = review["citation_review"]
    abstention = review["semantic_abstention"]
    lines = [
        "",
        "## Human review of saved answers",
        "",
        f"The submitted review covers **{review['reviewed_questions']} questions**. "
        "The table shows human correctness scores on the 30 answerable questions.",
        "",
        "| Group | Points earned | Points possible | Score |",
        "| --- | ---: | ---: | ---: |",
    ]
    for label, key in (
        ("TS 23.501", "ts_23_501"),
        ("TS 24.501", "ts_24_501"),
        ("Cross-specification", "transversal"),
        ("**All answerable**", "overall"),
    ):
        row = correctness[key]
        points, maximum = row["points"], row["maximum"]
        lines.append(f"| {label} | {points} | {maximum} | {points / maximum:.1%} |")
    lines += [
        "",
        f"- **Correctness outcomes** — {outcomes['2']} fully correct, {outcomes['1']} partly "
        f"correct, and {outcomes['0']} incorrect or without a usable answer.",
        f"- **Faithfulness** — {claims['fully_supported']}/{claims['total']} claims "
        f"({claims['fully_supported'] / claims['total']:.2%}) were fully supported by the "
        f"supplied context across {claims['answers_with_claims']} answers with factual claims.",
        f"- **Citation support** — Of {citations['total']} source-level review entries, "
        f"{citations['supported']} were fully supported, {citations['partially_supported']} "
        f"partially supported, {citations['unsupported']} unsupported, and {citations['mixed']} "
        "mixed. An entry can cover multiple claims. Structural citation checks are separate.",
        f"- **Semantic abstention** — {abstention['passed']}/{abstention['total']} outside-corpus "
        f"cases passed human review. The review flagged {abstention['flagged_cases']} cases for "
        "unsupported information or fabricated citations.",
        "",
        *review["observations"],
        "",
        "[Completed review workbook](manual_review.md) · "
        "[Submitted review](human_review_completed.txt) · "
        "[Per-question scores and aggregates](aggregated/human_review_metrics.json)",
    ]
    return lines


def charts(output, retrieval, routing, latency):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    folder = output / "charts"
    folder.mkdir(exist_ok=True)
    runs = {
        mode: row["overall"]
        for mode, row in retrieval["configurations"].items()
        if row["overall"]["count"]
    }

    def bars(filename, rows, metrics, title):
        if not rows:
            return
        fig, ax = plt.subplots(figsize=(9, 4.5), layout="constrained")
        indices = np.arange(len(rows))
        width = 0.78 / len(metrics)
        for i, metric in enumerate(metrics):
            ax.bar(
                indices + (i - (len(metrics) - 1) / 2) * width,
                [v[metric] for v in rows.values()],
                width,
                label=metric,
            )
        ax.set_xticks(indices, [f"{k.replace('_', ' ')}\nn={v['count']}" for k, v in rows.items()])
        ax.set_ylim(0, 1.04)
        ax.set_title(title)
        ax.legend()
        fig.savefig(folder / filename, dpi=160)
        plt.close(fig)

    bars("recall.png", runs, ("recall@3", "recall@5", "recall@10"), "Section Recall@K")
    bars("mrr.png", runs, ("mrr@5", "mrr@10"), "Section MRR")
    bars("ndcg.png", runs, ("ndcg@5", "ndcg@10"), "Section nDCG")
    pairs = {k: v for k, v in retrieval["reranking"].items() if v["count"]}
    if pairs:
        fig, ax = plt.subplots(figsize=(7.5, 4.5), layout="constrained")
        bottom = np.zeros(len(pairs))
        for outcome in ("improved", "unchanged", "reduced"):
            counts = [v["outcomes"].get(outcome, 0) for v in pairs.values()]
            ax.bar(list(pairs), counts, bottom=bottom, label=outcome)
            bottom += counts
        ax.set_ylabel("Matched questions")
        ax.set_title("Reranking impact on section nDCG@5")
        ax.legend()
        fig.savefig(folder / "reranking_impact.png", dpi=160)
        plt.close(fig)
    classifier = routing["classification"]
    if classifier["count"]:
        labels = list(classifier["confusion_matrix"])
        matrix = [[classifier["confusion_matrix"][a][b] for b in labels] for a in labels]
        fig, ax = plt.subplots(figsize=(6, 4.5), layout="constrained")
        ax.imshow(matrix, cmap="Blues")
        for y, row in enumerate(matrix):
            for x, v in enumerate(row):
                ax.text(
                    x,
                    y,
                    str(v),
                    ha="center",
                    va="center",
                    color="white" if v > max(map(max, matrix)) / 2 else "black",
                )
        ax.set_xticks(range(len(labels)), labels)
        ax.set_yticks(range(len(labels)), labels)
        ax.set(
            xlabel="Predicted",
            ylabel="Expected",
            title=f"Specification routing confusion matrix (n={classifier['count']})",
        )
        fig.savefig(folder / "routing_confusion.png", dpi=160)
        plt.close(fig)
    bars(
        "routing_comparison.png",
        {k: v for k, v in routing["retrieval_comparison"].items() if v["count"]},
        ROUTING_METRICS,
        "Hybrid + reranking by specification scope",
    )
    focus = latency.get("generation") or latency.get("hybrid", {})
    focus = {k: v for k, v in focus.items() if k not in ("total_ms", "provider_pacing_ms")}
    if focus:
        fig, ax = plt.subplots(figsize=(7.5, 4.5), layout="constrained")
        ax.barh(
            [k.removesuffix("_ms").replace("_", " ") for k in focus],
            [v["median"] for v in focus.values()],
        )
        ax.set_xscale("log")
        ax.set_xlabel("Median milliseconds (log scale)")
        ax.set_title(
            "Production generation latency"
            if latency.get("generation")
            else "Hybrid retrieval latency"
        )
        fig.savefig(folder / "latency.png", dpi=160)
        plt.close(fig)


def report(run, cases, chunks):
    verify_outputs(run, cases, chunks)
    human_review = human_review_section(run)
    results, routing, latency = aggregate(run)
    aggregate_dir = run.output / "aggregated"
    save_json(aggregate_dir / "retrieval_metrics.json", results)
    save_json(aggregate_dir / "routing_metrics.json", routing)
    save_json(aggregate_dir / "latency_metrics.json", latency)
    with (run.output / "comparison.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=["configuration", "category", "count", *METRICS])
        writer.writeheader()
        for mode, row in results["configurations"].items():
            for category, record in (("all", row["overall"]), *row["categories"].items()):
                writer.writerow({"configuration": mode, "category": category} | record)
    review_file(run, cases)
    rendered = False
    try:
        charts(run.output, results, routing, latency)
        rendered = True
    except ModuleNotFoundError as error:
        if error.name != "matplotlib":
            raise
    generation = run.data["generation"]["records"]
    negative = [r for r in generation.values() if r["exact_refusal"] is not None]
    routes = routing["classification"]
    comparison_count = routing["retrieval_comparison"]["oracle"]["count"]
    text = [
        "# Phase 9 evaluation report — benchmark v1.0",
        f"Last derived from checkpoints at `{now()}`.",
        f"Dataset verified. {len(cases)} unique questions, {len(chunks):,} frozen chunks, "
        "30 answerable cases and three outside-corpus cases.",
        "## Progress",
        "| Configuration | Cases | Candidate Recall@20 | Recall@5 | MRR@5 | nDCG@5 |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
    ]

    def fmt(value):
        return "—" if value is None else f"{value:.4f}"

    for name, record in results["configurations"].items():
        data = record["overall"]
        cols = ("candidate_recall@20", "recall@5", "mrr@5", "ndcg@5")
        text.append(
            f"| {name} | {data['count']}/30 | " + " | ".join(fmt(data[k]) for k in cols) + " |"
        )
    text += [
        "",
        f"Automatic routing decisions: **{routes['count']}/30**. Accuracy "
        f"{fmt(routes['accuracy'])}, macro F1 {fmt(routes['macro_f1'])}, "
        f"fallbacks {routes['fallback_count']}. Matched routing retrieval comparisons: "
        f"**{comparison_count}/30**.",
        "",
        f"Production generation: **{len(generation)}/33**. Outside-corpus cases: "
        f"**{len(negative)}/3**. Exact refusals among executed negative cases: "
        f"**{sum(r['exact_refusal'] for r in negative)}/{len(negative)}**."
        if negative
        else f"Production generation: **{len(generation)}/33**. "
        "Outside-corpus cases: **0/3**. Exact refusal compliance pending.",
        "",
        "## Reranking",
    ]
    for name, row in results["reranking"].items():
        counts = row["outcomes"]
        text.append(
            f"- {name}: {row['count']} matched, {counts.get('improved', 0)} improved, "
            f"{counts.get('unchanged', 0)} unchanged, {counts.get('reduced', 0)} reduced "
            "section nDCG@5. Per-question movements are in the retrieval metrics JSON."
        )
    kaggle = run.manifest.get("kaggle_reranking")
    output_option = ""
    if kaggle:
        runtime = kaggle["runtime"]
        output_option = " --output " + quote(kaggle["output_checkpoint"])
        text += [
            "",
            f"Kaggle scored **{kaggle['unique_pairs']:,} unique pairs** in FP32 on a "
            f"**{runtime['gpu']}**. Model setup took {runtime['model_load_seconds']:.2f} s "
            f"and the timed scoring batch took {runtime['scoring_seconds']:.2f} s.",
            "The batch duration is reported separately from per-question CPU latency. "
            "The routing comparison and production generation retain their local measurements.",
            "[Input archive](inputs/kaggle-rerank-input.zip) · "
            "[Original GPU scores](inputs/kaggle-rerank-scores.json)",
        ]
    if comparison_count:
        text.extend(
            [
                "",
                "## Retrieval under different routing scopes",
                "",
                "| Scope | Matched cases | Recall@5 | Recall@10 | MRR@5 |",
                "| --- | ---: | ---: | ---: | ---: |",
            ]
        )
        for scope, row in routing["retrieval_comparison"].items():
            scores = " | ".join(fmt(row[key]) for key in ROUTING_METRICS)
            text.append(f"| {scope} | {row['count']} | {scores} |")
    if generation:
        text.extend(
            [
                "",
                "## Recorded answers",
                "",
                "| Case | Effective route | Evidence tokens | Citations | Exact refusal |",
                "| --- | --- | ---: | ---: | --- |",
            ]
        )
        for identifier, row in sorted(generation.items()):
            answer = row["answer"]
            selected = (answer["routing"] or {}).get("route", "—")
            refusal = row["exact_refusal"] if row["exact_refusal"] is not None else "—"
            text.append(
                f"| {identifier} | {selected} | {answer['context_tokens']} | "
                f"{len(answer['citations'])} | {refusal} |"
            )
    text.extend(human_review)
    if latency.get("hybrid") or latency.get("routing") or latency.get("generation"):
        text.extend(
            [
                "",
                "## Latency in milliseconds",
                "",
                "| Configuration and stage | Samples | Mean | Median | p95 |",
                "| --- | ---: | ---: | ---: | ---: |",
            ]
        )
        for name in ("hybrid", "hybrid_reranked", "routing", "generation"):
            for key, row in latency.get(name, {}).items():
                figures = " | ".join(fmt(row[k]) for k in ("mean", "median", "p95"))
                text.append(f"| {name} / {key} | {row['count']} | {figures} |")
    text += [
        "",
        "## Method and limitations",
        "",
        "- Distinct section identity uses specification, version, printed identifier, and title. "
        "The candidate metric deduplicates the 20 retrieved chunks. Final metrics deduplicate "
        "the first 10 chunks in rank order and use the first K resulting sections without refill.",
        "- Grades are the maximum frozen judgment in each section. Recall and MRR include grades "
        "1 and 2, nDCG uses exponential gains, and precision uses K as its denominator. "
        "Unjudged rows carry null in the raw data and contribute no credited gain. "
        "Recall measures coverage of the judged relevant section set.",
        "- Retrieval scope is the benchmark oracle. Routing comparisons use matched cases and "
        "reuse identical per-question scopes. Counts can differ during an in-progress run.",
        "- The recall denominator includes all positively judged sections, including any "
        "secondary evidence outside the oracle scope.",
        "- Timing records are milliseconds. Dense timing excludes embedding. API pacing "
        "is recorded separately, and replayed provider completions are excluded from latency "
        "aggregates. p95 is suppressed for fewer than five observations. The reranking-only "
        "timing excludes its cached candidate retrieval.",
        "- Human review covers correctness, faithfulness, semantic citation support, "
        "and semantic abstention. Automated identifier and metadata validation checks "
        "citation structure and exact chunk identity.",
        "- Relevance judgments are sparse and manually frozen. Valid alternatives can be unjudged.",
        "",
        "## Hardware and model configuration",
        "",
        "See [run manifest](run.json) for CPU, device availability, library versions, "
        "preflight and model settings by session. Complete timings are in "
        "[latency metrics](aggregated/latency_metrics.json).",
        "",
        (
            "Charts cover completed stages."
            if rendered
            else "Charts require Matplotlib. Regenerate them with the report stage."
        ),
        "",
        "## Files",
        "",
        "- [Run manifest](run.json)",
        *[f"- [Raw {name}](raw/{name}.json)" for name in run.data],
        "- [Retrieval and reranking metrics](aggregated/retrieval_metrics.json)",
        "- [Routing metrics](aggregated/routing_metrics.json)",
        "- [Latency metrics](aggregated/latency_metrics.json)",
        "- [Comparison CSV](comparison.csv)",
        "- [Human review workbook](manual_review.md)",
        *[
            f"- [Chart {p.stem}](charts/{p.name})"
            for p in sorted((run.output / "charts").glob("*.png"))
        ],
        "",
        "## Resume the same run",
        "",
        "From the repository root, link the local model caches and resume. Completed cases are "
        "skipped. To prioritize the remaining answers, add `--stage generation`.",
        "",
        "```bash",
        'phase9_cache="$(mktemp -d /tmp/phase9-hf-XXXXXX)"',
        'ln -s "$PWD/.cache/huggingface/hub/models--BAAI--bge-m3" "$phase9_cache/"',
        'ln -s "$HOME/.cache/huggingface/hub/models--BAAI--bge-reranker-v2-m3" "$phase9_cache/"',
        'export HF_HUB_CACHE="$phase9_cache" HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1',
        "export OMP_NUM_THREADS=8 MKL_NUM_THREADS=8 MPLCONFIGDIR=/tmp/phase9-mpl",
        ".cache/cpu-validation/bin/python -m evaluation.run_benchmark --resume" + output_option,
        "```",
        "",
        "The `report` stage rebuilds outputs without calling models. A new run uses a separate "
        "`--output` directory.",
    ]
    (run.output / "evaluation_report_draft.md").write_text("\n".join(text) + "\n")
