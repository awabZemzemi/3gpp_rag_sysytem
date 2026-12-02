"""Run the frozen Phase 9 benchmark through the production retrieval and answer functions."""

import argparse
import fcntl
import json
import os
import platform
import re
from collections import Counter, defaultdict
from contextlib import ExitStack, closing, contextmanager
from dataclasses import asdict
from datetime import UTC, datetime
from importlib.metadata import version
from pathlib import Path
from time import perf_counter, sleep
from unittest.mock import patch

import tiktoken
from dotenv import load_dotenv
from groq import APIError
from groq.types.chat import ChatCompletion
from qdrant_client import QdrantClient

from evaluation.benchmark_metrics import (
    CONFIGURATIONS,
    annotate,
    digest,
    load_benchmark,
    require,
    retrieval_metrics,
    section_qrels,
)
from src.generation.answer import GenerationConfig
from src.groq_client import GROQ_MODEL, failure_reason, get_groq_client
from src.retrieval import cli, embeddings, vector_store
from src.retrieval.bm25 import KeywordIndex, get_keyword_index
from src.retrieval.reranker import RerankConfig
from src.retrieval.reranker import _load_model as reranker_cache
from src.retrieval.router import MIN_CONFIDENCE, ROUTE_SPECIFICATIONS, route_question

POOL, TOP_K, RRF = 20, 10, 60
RAW_NAMES = (*CONFIGURATIONS, "routing", "generation")
STOP_ERRORS = {"rate_limited", "authentication_error", "model_unavailable"}
DEFAULT_OUTPUT = Path("evaluation/results")


def now() -> str:
    return datetime.now(UTC).isoformat()


def save_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    with tmp.open("w", encoding="utf-8") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2, allow_nan=False)
        stream.write("\n")
    tmp.replace(path)


class Checkpoint:
    def __init__(self, output: Path, fingerprint: dict, config: dict, resume: bool):
        self.output = output
        path = output / "run.json"
        if path.exists():
            self.manifest = json.loads(path.read_text())
            require(resume, "Use --resume for this run, or choose a new --output directory.")
            require(
                self.manifest["fingerprints"] == fingerprint
                and self.manifest["configuration"] == config,
                "Dataset or model configuration has changed. Start a separate run.",
            )
        else:
            require(
                not (output / "raw").exists(), "Existing raw outputs need their original run.json."
            )
            self.manifest = {
                "started_at": now(),
                "fingerprints": fingerprint,
                "configuration": config,
                "sessions": [],
            }
            save_json(path, self.manifest)
        self.data = {}
        for label in RAW_NAMES:
            dest = output / "raw" / f"{label}.json"
            self.data[label] = (
                json.loads(dest.read_text())
                if dest.exists()
                else {"records": {}, "pending": {}, "interruptions": []}
            )
            if not dest.exists():
                self.save(label)

    def save(self, label: str):
        save_json(self.output / "raw" / f"{label}.json", self.data[label])

    def record(self, label: str, case_id: str, row: dict):
        target = self.data[label]
        require(case_id not in target["records"], f"Duplicate result for {label}/{case_id}.")
        target["records"][case_id] = {"finished_at": now()} | row
        target["pending"].pop(case_id, None)
        self.save(label)


class ProviderStop(Exception):
    def __init__(self, reason: str, headers: dict | None = None):
        super().__init__(reason)
        self.reason = reason
        self.headers = headers or {}


def rate_headers(headers):
    return {
        key.lower(): val
        for key, val in headers.items()
        if key.lower().startswith("x-ratelimit-") or key.lower() == "retry-after"
    }


def delay_seconds(value: str) -> float:
    if re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", value):
        return float(value)
    units = {"ms": 0.001, "s": 1, "m": 60, "h": 3600}
    return sum(float(n) * units[u] for n, u in re.findall(r"(\d+(?:\.\d+)?)(ms|s|m|h)", value))


class Provider:
    """Observe the shared SDK at its request boundary. Journal each successful completion."""

    def __init__(self):
        self.completions = get_groq_client().chat.completions
        self.original = self.completions.with_raw_response.create
        self.headers = {}
        self.reset_at = 0.0

    @contextmanager
    def trace(self, run: Checkpoint, label: str, key: str):
        data = run.data[label]
        journal = data["pending"].setdefault(key, {})
        events = []
        attempts = Counter()

        def create(**kwargs):
            user = next(m["content"] for m in kwargs["messages"] if m["role"] == "user")
            kind = "generation" if user.lstrip().startswith('{"question":') else "routing"
            attempts[kind] += 1
            request_key = kind if attempts[kind] == 1 else f"{kind}:{attempts[kind]}"
            signature = digest(json.dumps(kwargs, sort_keys=True).encode())
            previous = journal.get(request_key)
            if previous:
                require(previous["signature"] == signature, f"Request changed on resume: {key}.")
                events.append(previous["event"] | {"resumed": True})
                return ChatCompletion.model_validate(previous["response"])

            reserved = None
            waiting = 0.0
            if int(self.headers.get("x-ratelimit-remaining-requests", "1")) <= 0:
                raise ProviderStop("request_quota", self.headers)
            if "x-ratelimit-remaining-tokens" in self.headers:
                encoder = tiktoken.get_encoding("o200k_harmony")
                reserved = (
                    sum(len(encoder.encode_ordinary(m["content"])) for m in kwargs["messages"])
                    + kwargs["max_completion_tokens"]
                    + 96
                )
                remaining = int(self.headers["x-ratelimit-remaining-tokens"])
                limit = int(self.headers.get("x-ratelimit-limit-tokens", str(reserved)))
                if reserved > limit:
                    raise ProviderStop("request_exceeds_token_limit", self.headers)
                if reserved > remaining:
                    waiting = max(0.0, self.reset_at - perf_counter())
                    if waiting:
                        sleep(waiting)

            start = perf_counter()
            event = {
                "kind": kind,
                "started_at": now(),
                "request_config": {k: v for k, v in kwargs.items() if k != "messages"},
                "pacing_wait_ms": round(waiting * 1000, 3),
                "reserved_tokens": reserved,
                "context_sent": user if kind == "generation" else None,
            }
            try:
                raw = self.original(**kwargs)
                reply = raw.parse()
            except APIError as exc:
                response = getattr(exc, "response", None)
                event |= {
                    "status": getattr(exc, "status_code", None),
                    "error": failure_reason(exc),
                    "rate_limits": rate_headers(response.headers) if response is not None else {},
                    "duration_ms": (perf_counter() - start) * 1000,
                }
                events.append(event)
                if event["error"] in STOP_ERRORS:
                    data["interruptions"].append({"id": key, **event})
                    run.save(label)
                    raise ProviderStop(event["error"], event["rate_limits"]) from None
                raise
            self.headers = rate_headers(raw.headers)
            self.reset_at = (
                perf_counter()
                + delay_seconds(self.headers.get("x-ratelimit-reset-tokens", ""))
                + 0.5
            )
            event |= {
                "status": raw.status_code,
                "rate_limits": self.headers,
                "usage": reply.usage.model_dump(mode="json") if reply.usage else None,
                "duration_ms": (perf_counter() - start) * 1000,
            }
            events.append(event)
            journal[request_key] = {
                "signature": signature,
                "event": event,
                "response": reply.model_dump(mode="json"),
            }
            run.save(label)
            return reply

        with patch.object(self.completions, "create", side_effect=create):
            yield events


@contextmanager
def trace_stages():
    totals = defaultdict(float)
    candidates = []

    def timed(original, key):
        def wrapped(*args, **kwargs):
            start = perf_counter()
            try:
                return original(*args, **kwargs)
            finally:
                totals[key] += (perf_counter() - start) * 1000

        return wrapped

    original_rerank = timed(cli.rerank, "rerank_ms")

    def rerank(question, hits, top_k, config):
        candidates.extend(hits)
        return original_rerank(question, hits, top_k, config)

    def dense(original):
        def wrapped(*args, **kwargs):
            start = perf_counter()
            previous = totals["embedding_ms"]
            try:
                return original(*args, **kwargs)
            finally:
                totals["dense_ms"] += (perf_counter() - start) * 1000 - (
                    totals["embedding_ms"] - previous
                )

        return wrapped

    with ExitStack() as stack:
        for obj, name, key in (
            (vector_store, "embed", "embedding_ms"),
            (KeywordIndex, "search", "bm25_ms"),
            (cli, "fuse", "fusion_ms"),
            (cli, "route_question", "routing_ms"),
            (cli, "build_context", "context_ms"),
        ):
            stack.enter_context(patch.object(obj, name, timed(getattr(obj, name), key)))
        stack.enter_context(
            patch.object(vector_store.VectorStore, "search", dense(vector_store.VectorStore.search))
        )
        stack.enter_context(patch.object(cli, "rerank", rerank))
        yield totals, candidates


def options(question, mode="hybrid", scope=None, rerank=False, route=False, top_k=TOP_K):
    return argparse.Namespace(
        question=question,
        mode=mode,
        specification=scope,
        rerank=rerank,
        route=route,
        candidate_k=POOL,
        top_k=top_k,
        dense_candidates=POOL,
        bm25_candidates=POOL,
        rrf_constant=RRF,
        context_tokens=None,
        max_generation_tokens=None,
    )


def make_row(case, pool, hits, stages, chunks):
    grades = section_qrels(case["relevance_judgments"], chunks)
    judgments = {j["chunk_id"]: j["grade"] for j in case["relevance_judgments"]}
    return {
        "id": case["id"],
        "category": case["category"],
        "question": case["question"],
        "candidates": annotate(pool, grades, judgments),
        "hits": annotate(hits, grades, judgments),
        "metrics": retrieval_metrics(pool, hits, grades),
        "timings_ms": dict(stages),
    }


def model_warmth():
    return {
        "embedding_loaded": embeddings._model is not None,
        "reranker_loaded": bool(reranker_cache.cache_info().currsize),
    }


def retrieval(run, cases, chunks, rerank_enabled):
    for case in cases:
        identifier = case["id"]
        scope = ROUTE_SPECIFICATIONS[case["expected_route"]]
        for mode in ("dense", "bm25", "hybrid"):
            label = f"{mode}_reranked" if rerank_enabled else mode
            if identifier in run.data[label]["records"]:
                continue
            start = perf_counter()
            warmth = model_warmth()
            ranked = []
            with trace_stages() as (stages, _):
                if rerank_enabled:
                    baseline = run.data[mode]["records"].get(identifier)
                    require(baseline is not None, f"Run baseline first for {identifier}/{mode}.")
                    pool = baseline["candidates"]
                    ranked = cli.rerank(case["question"], pool, len(pool), RerankConfig.from_env())
                    hits = ranked[:TOP_K]
                else:
                    args = options(case["question"], mode, scope, top_k=POOL)
                    pool = cli.retrieve_question(args)["results"]
                    hits = pool[:TOP_K]
            stages["total_ms"] = (perf_counter() - start) * 1000
            row = make_row(case, pool, hits, stages, chunks)
            if rerank_enabled:
                grades = section_qrels(case["relevance_judgments"], chunks)
                judgments = {j["chunk_id"]: j["grade"] for j in case["relevance_judgments"]}
                row["reranked_candidates"] = annotate(ranked, grades, judgments)
            run.record(
                label,
                identifier,
                row
                | {
                    "scope": scope,
                    "rerank": rerank_enabled,
                    "model_warmth": warmth,
                },
            )
            print(f"{label} {identifier}", flush=True)


def check_provider(events):
    for event in events:
        if event.get("error") in STOP_ERRORS:
            raise ProviderStop(event["error"], event["rate_limits"])


def routing(run, cases, provider):
    for case in cases:
        identifier = case["id"]
        if identifier in run.data["routing"]["records"]:
            continue
        started = perf_counter()
        with provider.trace(run, "routing", identifier) as events:
            decision = route_question(case["question"])
            check_provider(events)
        run.record(
            "routing",
            identifier,
            {
                "id": identifier,
                "category": case["category"],
                "question": case["question"],
                "expected_route": case["expected_route"],
                "decision": decision.model_dump(mode="json"),
                "provider_calls": events,
                "timings_ms": {"routing_ms": (perf_counter() - started) * 1000},
            },
        )
        print(f"routing {identifier}", flush=True)


def routing_effect(run, cases, chunks):
    data = run.data["routing"]
    for case in cases:
        identifier = case["id"]
        row = data["records"].get(identifier)
        if not row:
            continue
        oracle = run.data["hybrid_reranked"]["records"].get(identifier)
        if not oracle:
            continue
        scopes = {
            "no_routing": None,
            "oracle": ROUTE_SPECIFICATIONS[case["expected_route"]],
            "automatic": ROUTE_SPECIFICATIONS[row["decision"]["route"]],
        }
        comparison = row.setdefault("retrieval_comparison", {})
        by_scope = {r["scope"]: (name, r) for name, r in comparison.items()}
        by_scope[scopes["oracle"]] = ("oracle", oracle)
        for name, scope in scopes.items():
            if name in comparison:
                continue
            if scope in by_scope:
                previous, reused = by_scope[scope]
                comparison[name] = reused | {"reused_from": previous}
            else:
                start = perf_counter()
                with trace_stages() as (stages, pool):
                    args = options(case["question"], scope=scope, rerank=True)
                    hits = cli.retrieve_question(args)["results"]
                stages["total_ms"] = (perf_counter() - start) * 1000
                result = make_row(case, pool, hits, stages, chunks) | {"scope": scope}
                comparison[name] = result
                by_scope[scope] = (name, result)
            run.save("routing")
            print(f"routing comparison {identifier} {name}", flush=True)


def verify_citations(answer, context, chunks):
    ids = list(dict.fromkeys(re.findall(r"\[(S[1-9][0-9]*)\]", answer["answer"])))
    resolved = answer["citations"]
    valid = ids == [c["source_id"] for c in resolved]
    for source in resolved:
        reported = context.sources.get(source["source_id"])
        original = chunks.get(source["chunk_id"])
        valid &= (
            reported is not None
            and original is not None
            and reported.text == original["text"]
            and all(original[k] == v for k, v in source.items() if k != "source_id")
            and reported.model_dump(exclude={"text"}) == source
        )
    return {"identifiers": ids, "identifiers_and_metadata_valid": valid}


def generation(run, cases, provider, chunks):
    for case in cases:
        identifier = case["id"]
        if identifier in run.data["generation"]["records"]:
            continue
        start = perf_counter()
        warmth = model_warmth()
        with (
            trace_stages() as (stages, pool),
            provider.trace(run, "generation", identifier) as events,
        ):
            args = options(case["question"], rerank=True, route=True, top_k=5)
            answer, hits, context = cli.ask_question(args)
            check_provider(events)
        completions = [call for call in events if call["kind"] == "generation"]
        actual = completions[0]["context_sent"] if completions else None
        if completions:
            require(
                all(call["context_sent"] == context.payload for call in completions),
                f"Actual Groq context mismatch for {identifier}.",
            )
            stages["generation_ms"] = sum(call["duration_ms"] for call in completions)
        stages["total_ms"] = (perf_counter() - start) * 1000
        run.record(
            "generation",
            identifier,
            {
                "id": identifier,
                "category": case["category"],
                "question": case["question"],
                "answer": answer,
                "candidates": pool,
                "final_hits": hits,
                "actual_context_sent": actual,
                "context_sources": {k: v.model_dump() for k, v in context.sources.items()},
                "provider_calls": events,
                "timings_ms": dict(stages),
                "citation_check": verify_citations(answer, context, chunks),
                "exact_refusal": (
                    answer["answer"] == case["expected_refusal"]
                    if case["expected_route"] is None
                    else None
                ),
                "semantic_abstention": None,
                "model_warmth": warmth,
            },
        )
        print(f"generation {identifier}", flush=True)


def preflight(chunks, check_groq):
    load_dotenv(".env", override=False)
    os.environ.pop("GROQ_LOG", None)
    start = perf_counter()
    name = os.getenv("QDRANT_COLLECTION", "3gpp_5g_chunks")
    with closing(
        QdrantClient(
            url=os.getenv("QDRANT_URL", "http://127.0.0.1:6333"),
            timeout=10,
            check_compatibility=False,
        )
    ) as client:
        metadata = client.get_collection(name)
        count = client.count(name, exact=True).count
        require(count == len(chunks), "Qdrant's exact point count differs from the frozen corpus.")
        editions = Counter(
            (c["specification_id"], c["release"], c["version"]) for c in chunks.values()
        )
        store = vector_store.VectorStore(client, name, embeddings.MODEL_DIMENSION)
        store.check_collection()
        require(
            all(store.count(*ed) == n for ed, n in editions.items()),
            "Qdrant edition counts differ from the frozen corpus.",
        )
    qdrant_ms = (perf_counter() - start) * 1000
    start = perf_counter()
    index = get_keyword_index()
    require(
        bool(index.search("T3510", 1, "TS 24.501")) and bool(index.search("AMF", 1, "TS 23.501")),
        "BM25 smoke query failed.",
    )
    bm25_ms = (perf_counter() - start) * 1000
    result = {
        "qdrant_collection": name,
        "qdrant_points": count,
        "qdrant_status": metadata.status.value,
        "bm25_accessible": True,
        "qdrant_preflight_ms": qdrant_ms,
        "bm25_load_and_check_ms": bm25_ms,
    }
    if check_groq:
        try:
            model = next(
                (m for m in get_groq_client().models.list().data if m.id == GROQ_MODEL), None
            )
        except APIError as exc:
            raise ProviderStop(failure_reason(exc)) from None
        require(model is not None and model.active, "Configured Groq model is not active.")
        result["groq_active_model"] = model.id
    return result


def config():
    return {
        "benchmark_version": "1.0",
        "candidate_k": POOL,
        "retrieval_top_k": TOP_K,
        "generation_top_k": 5,
        "rrf_constant": RRF,
        "groq_model": GROQ_MODEL,
        "routing_min_confidence": MIN_CONFIDENCE,
        "routing_temperature": 0,
        "routing_max_completion_tokens": 384,
        "generation_temperature": 0,
        "generation": asdict(GenerationConfig.from_env()),
        "reranker": asdict(RerankConfig.from_env()),
        "embedding": embeddings.EMBEDDING_SIGNATURE,
    }


def hardware():
    import torch

    cpu = next(
        (
            line.split(":", 1)[1].strip()
            for line in Path("/proc/cpuinfo").read_text().splitlines()
            if line.startswith("model name")
        ),
        platform.processor(),
    )
    return {
        "platform": platform.platform(),
        "processor": cpu,
        "logical_cpus": os.cpu_count(),
        "cuda_available": torch.cuda.is_available(),
        "torch_threads": torch.get_num_threads(),
        "versions": {
            p: version(p)
            for p in ("torch", "sentence-transformers", "groq", "qdrant-client", "rank-bm25")
        },
    }


def main():
    from evaluation.benchmark_report import report

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--stage",
        choices=(
            "baseline",
            "rerank",
            "routing",
            "routing-retrieval",
            "generation",
            "report",
            "all",
        ),
        default="all",
    )
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--ids", nargs="+")
    args = parser.parse_args()
    cases, chunks, fingerprint = load_benchmark()
    ids = set(args.ids or [q["id"] for q in cases])
    require(ids <= {q["id"] for q in cases}, "Unknown benchmark question ID.")
    selected = [q for q in cases if q["id"] in ids]
    answerable = [q for q in selected if q["include_in_routing_accuracy"]]
    args.output.mkdir(parents=True, exist_ok=True)
    with (args.output / ".run.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        settings = config()
        if args.stage == "report":
            state = Checkpoint(args.output, fingerprint, settings, args.resume)
            report(state, cases, chunks)
            return
        needs_groq = args.stage in {"routing", "generation", "all"}
        check = preflight(chunks, needs_groq)
        state = Checkpoint(args.output, fingerprint, settings, args.resume)
        record = {
            "started_at": now(),
            "stage": args.stage,
            "hardware": hardware(),
            "preflight": check,
            "selected_question_ids": [q["id"] for q in selected],
        }
        state.manifest["sessions"].append(record)
        save_json(args.output / "run.json", state.manifest)
        try:
            if args.stage in {"baseline", "all"}:
                retrieval(state, answerable, chunks, False)
            if args.stage in {"rerank", "all"}:
                retrieval(state, answerable, chunks, True)
            if args.stage in {"routing", "all"}:
                routing(state, answerable, Provider())
            if args.stage in {"routing-retrieval", "all"}:
                routing_effect(state, answerable, chunks)
            if args.stage in {"generation", "all"}:
                generation(state, selected, Provider(), chunks)
        except ProviderStop as exc:
            record["interruption"] = {"reason": exc.reason, "rate_limits": exc.headers}
            label = "generation" if exc.headers and args.stage == "generation" else args.stage
            if label in state.data:
                state.data[label]["interruptions"].append(record["interruption"] | {"time": now()})
                state.save(label)
            print(
                f"Provider stopped: {exc.reason}. Completed results are checkpointed.", flush=True
            )
            raise SystemExit(2) from None
        except KeyboardInterrupt:
            record["interruption"] = {"reason": "interrupted"}
            raise SystemExit(130) from None
        finally:
            record["finished_at"] = now()
            if embeddings._model is not None:
                record["hardware"]["embedding_device"] = str(embeddings.get_model().device)
            save_json(args.output / "run.json", state.manifest)
            report(state, cases, chunks)


if __name__ == "__main__":
    main()
