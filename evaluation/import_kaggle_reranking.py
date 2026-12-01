"""Import GPU scores into a separate Phase 9 checkpoint without running models."""

import argparse
import fcntl
import json
from math import isfinite
from pathlib import Path
from shutil import copy2, copytree
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from evaluation.benchmark_metrics import annotate, digest, load_benchmark, require, section_qrels
from evaluation.benchmark_report import report
from evaluation.run_benchmark import Checkpoint, make_row, now, save_json

MODES = ("dense", "bm25", "hybrid")


def unique_object(items):
    result = {}
    for key, value in items:
        require(key not in result, f"Duplicate JSON key: {key}.")
        result[key] = value
    return result


def load_scores(bundle_path, score_path, fingerprint, configuration):
    with ZipFile(bundle_path) as archive:
        require(archive.namelist() == ["rerank-input.json"], "Unexpected reranking archive files.")
        payload = archive.read("rerank-input.json")
    bundle = json.loads(payload, object_pairs_hook=unique_object)
    result = json.loads(score_path.read_bytes(), object_pairs_hook=unique_object)
    settings = bundle["reranker"]
    require(
        bundle["format_version"] == result["format_version"] == 1
        and result["input_sha256"] == digest(payload)
        and result["fingerprints"] == bundle["fingerprints"] == fingerprint
        and result["reranker"] == settings
        and all(settings[name] == value for name, value in configuration["reranker"].items())
        and settings["dtype"] == "float32",
        "The score file does not match the frozen inputs or reranker settings.",
    )
    scores = result["scores"]
    require(scores.keys() == bundle["pairs"].keys(), "Missing or unexpected pair IDs in scores.")
    require(
        all(type(value) in (int, float) and isfinite(value) for value in scores.values()),
        "Every reranker score must be a finite number.",
    )
    runtime = result["runtime"]
    require(
        runtime["device"].startswith("cuda:")
        and runtime["gpu"]
        and all(
            type(runtime[key]) in (int, float) and isfinite(runtime[key]) and runtime[key] > 0
            for key in ("model_load_seconds", "scoring_seconds")
        ),
        "Expected CUDA hardware metadata and positive elapsed times.",
    )
    return bundle, result


def rebuild(run, cases, chunks, bundle, scores):
    configuration = run.manifest["configuration"]
    top_k = configuration["retrieval_top_k"]
    cases = {case["id"]: case for case in cases if case["include_in_routing_accuracy"]}
    require(bundle["questions"].keys() == cases.keys(), "Unexpected questions in reranking input.")
    used_pairs = set()
    completed = now()
    for mode in MODES:
        baseline = run.data[mode]["records"]
        require(baseline.keys() == cases.keys(), f"Incomplete {mode} baseline.")
        rows = {}
        for identifier, case in cases.items():
            export = bundle["questions"][identifier]
            question = case["question"]
            require(
                export["question"] == baseline[identifier]["question"] == question,
                f"Question changed for {mode}/{identifier}.",
            )
            pool = baseline[identifier]["candidates"]
            require(len(pool) == configuration["candidate_k"], f"Wrong pool size for {identifier}.")
            scored = []
            for rank, (hit, entry) in enumerate(zip(pool, export["pools"][mode], strict=True), 1):
                chunk_id = hit["chunk_id"]
                pair = [question, f"{hit['section_title']}\n\n{hit['text']}"]
                pair_id = digest(
                    json.dumps(pair, ensure_ascii=False, separators=(",", ":")).encode()
                )
                require(
                    entry == {"chunk_id": chunk_id, "pair_id": pair_id}
                    and bundle["pairs"].get(pair_id) == pair
                    and all(hit[key] == value for key, value in chunks[chunk_id].items()),
                    f"Changed candidate at {mode}/{identifier}/{rank}.",
                )
                used_pairs.add(pair_id)
                scored.append(
                    hit | {"retrieval_rank": rank, "reranker_score": float(scores[pair_id])}
                )
            # Python's stable sort retains the original retrieval order when scores tie.
            scored.sort(key=lambda hit: hit["reranker_score"], reverse=True)
            ranked = [hit | {"rerank_rank": rank} for rank, hit in enumerate(scored, 1)]
            grades = section_qrels(case["relevance_judgments"], chunks)
            judgments = {j["chunk_id"]: j["grade"] for j in case["relevance_judgments"]}
            rows[identifier] = make_row(case, pool, ranked[:top_k], {}, chunks) | {
                "finished_at": completed,
                "reranked_candidates": annotate(ranked, grades, judgments),
                "scope": baseline[identifier]["scope"],
                "rerank": True,
                "score_source": "kaggle",
            }
        label = f"{mode}_reranked"
        run.data[label] = {"records": rows, "pending": {}, "interruptions": []}
        run.save(label)
    require(used_pairs == scores.keys(), "Some scores do not correspond to the baseline pools.")


def import_results(source, bundle_path, score_path, output):
    cases, chunks, fingerprint = load_benchmark()
    require(not output.exists(), f"Output already exists: {output}.")
    with TemporaryDirectory(prefix=".kaggle-rerank-", dir=output.parent) as directory:
        staging = Path(directory) / "checkpoint"
        staging.mkdir()
        with (source / ".run.lock").open("rb") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            copy2(source / "run.json", staging / "run.json")
            copytree(source / "raw", staging / "raw")
        manifest = json.loads((staging / "run.json").read_bytes())
        settings = manifest["configuration"]
        run = Checkpoint(staging, fingerprint, settings, resume=True)
        inputs = staging / "inputs"
        inputs.mkdir()
        bundle_copy = inputs / "kaggle-rerank-input.zip"
        scores_copy = inputs / "kaggle-rerank-scores.json"
        copy2(bundle_path, bundle_copy)
        copy2(score_path, scores_copy)
        bundle, result = load_scores(bundle_copy, scores_copy, fingerprint, settings)
        rebuild(run, cases, chunks, bundle, result["scores"])
        run.manifest["kaggle_reranking"] = {
            "imported_at": now(),
            "source_checkpoint": str(source),
            "output_checkpoint": str(output),
            "input_sha256": result["input_sha256"],
            "score_file_sha256": digest(scores_copy.read_bytes()),
            "unique_pairs": len(result["scores"]),
            "reranker": result["reranker"],
            "runtime": result["runtime"],
        }
        save_json(staging / "run.json", run.manifest)
        report(run, cases, chunks)
        require(not output.exists(), f"Output already exists: {output}.")
        staging.rename(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scores", type=Path)
    parser.add_argument(
        "--bundle", type=Path, default=Path("data/processed/kaggle-rerank-input.zip")
    )
    parser.add_argument("--source", type=Path, default=Path("evaluation/results"))
    parser.add_argument("--output", type=Path, default=Path("evaluation/results-kaggle"))
    args = parser.parse_args()
    import_results(args.source, args.bundle, args.scores, args.output)
    print(f"Imported 30 questions in each of three reranking modes to {args.output}.")


if __name__ == "__main__":
    main()
