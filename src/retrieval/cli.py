import argparse
import json
import os
import sys
from collections import defaultdict
from collections.abc import Iterator
from contextlib import closing, contextmanager
from pathlib import Path
from time import perf_counter

from dotenv import load_dotenv
from qdrant_client import QdrantClient
from qdrant_client.http.exceptions import ResponseHandlingException, UnexpectedResponse

from src.generation.answer import GenerationConfig, generate_answer
from src.generation.context import EvidenceContext, build_context

from .bm25 import get_keyword_index
from .corpus import PROCESSED_DIR, read_chunks
from .embeddings import DEFAULT_BATCH_SIZE, get_model
from .hybrid import DEFAULT_CANDIDATES, DEFAULT_RRF_CONSTANT, fuse
from .query_language import is_french, translate_for_bm25
from .reranker import DEFAULT_CANDIDATE_K, RerankConfig, rerank
from .router import ROUTE_SPECIFICATIONS, route_question
from .vector_store import VectorStore


def _positive_int(value: str) -> int:
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return number


@contextmanager
def open_vector_store(*, create: bool = False) -> Iterator[VectorStore]:
    load_dotenv(Path(".env"), override=False)
    url = os.environ.get("QDRANT_URL", "http://127.0.0.1:6333")
    collection = os.environ.get("QDRANT_COLLECTION", "3gpp_5g_chunks")
    with closing(QdrantClient(url=url, timeout=30)) as client:
        client.get_collections()
        dimension = get_model().get_embedding_dimension()
        if dimension is None or dimension < 1:
            raise ValueError("The embedding model did not report a vector dimension.")
        store = VectorStore(client, collection, dimension)
        store.check_collection(create=create)
        yield store


def _index(files: list[Path], batch_size: int) -> None:
    start = perf_counter()
    groups = defaultdict(list)
    for chunk in read_chunks(files or sorted(PROCESSED_DIR.glob("*-chunks.json"))):
        groups[(chunk.specification_id, chunk.release, chunk.version)].append(chunk)
    with open_vector_store(create=True) as store:
        print(
            f"Qdrant collection {store.collection} · {store.dimension} dimensions · "
            f"{get_model().device}"
        )
        for (specification, release, version), chunks in groups.items():
            spec_start = perf_counter()
            label = f"{specification} V{version} (Release {release})"
            print(f"Indexing {label} · {len(chunks):,} input chunks", flush=True)
            stats = store.index(chunks, batch_size)
            total = store.count(specification, release, version)
            print(
                f"{label} · {total:,} indexed · {stats.embedded:,} embedded · "
                f"{stats.metadata_updated:,} metadata updates · "
                f"{stats.unchanged:,} unchanged · {perf_counter() - spec_start:.1f}s"
            )
        print(f"Total command time: {perf_counter() - start:.1f}s")


def _retrieve(
    question: str, args: argparse.Namespace, limit: int, specification: str | None
) -> list[dict]:
    keyword_query = question
    if args.mode != "dense" and is_french(question):
        keyword_query = translate_for_bm25(question) or question
    if args.mode == "bm25":
        return get_keyword_index().search(keyword_query, limit, specification)
    with open_vector_store() as store:
        if args.mode == "dense":
            return store.search(question, limit, specification)
        dense = store.search(question, args.dense_candidates, specification)
    bm25 = get_keyword_index().search(keyword_query, args.bm25_candidates, specification)
    return fuse(dense, bm25, limit, args.rrf_constant)


def retrieve_question(args: argparse.Namespace) -> dict:
    question = args.question
    if not question.strip():
        raise ValueError("Question must contain text.")
    if args.rerank and args.candidate_k < args.top_k:
        raise ValueError("--candidate-k must be at least --top-k when reranking.")
    specification = args.specification
    routing = None
    if args.route:
        if specification is None:
            decision = route_question(args.question)
            specification = decision.specification
            routing = decision.model_dump(mode="json") | {"source": "groq"}
        else:
            routing = {
                "source": "manual",
                "route": next(
                    (r for r, spec in ROUTE_SPECIFICATIONS.items() if spec == specification), None
                ),
                "rationale": "Used the explicit specification filter.",
                "confidence": None,
                "fallback_used": False,
                "fallback_reason": None,
                "api_requests": 0,
            }
    limit = args.candidate_k if args.rerank else args.top_k
    hits = _retrieve(question, args, limit, specification)
    if args.rerank:
        hits = rerank(question, hits, args.top_k, RerankConfig.from_env())
    return {
        "question": args.question,
        "routing": routing,
        "specification_filter": specification,
        "retrieval_mode": args.mode,
        "results": hits,
    }


def _search(args: argparse.Namespace) -> list[dict] | dict:
    result = retrieve_question(args)
    return result if args.route else result["results"]


def ask_question(args: argparse.Namespace) -> tuple[dict, list[dict], EvidenceContext]:
    config = GenerationConfig.from_env(args.context_tokens, args.max_generation_tokens)
    retrieval = retrieve_question(args)
    hits = retrieval.pop("results")
    context = build_context(args.question, hits, config.context_tokens)
    reason = (retrieval["routing"] or {}).get("fallback_reason")
    blocked = (
        reason if reason in {"rate_limited", "authentication_error", "model_unavailable"} else None
    )
    generated = generate_answer(context, config.max_generation_tokens, blocked_reason=blocked)
    return retrieval | generated.model_dump(mode="json"), hits, context


def run(command: str, argv: list[str]) -> None:
    parser = argparse.ArgumentParser(prog=f"{Path(sys.argv[0]).name} {command}")
    if command == "index":
        parser.add_argument("files", type=Path, nargs="*", help="processed chunk JSON files")
        parser.add_argument("--batch-size", type=_positive_int, default=DEFAULT_BATCH_SIZE)
    elif command == "route":
        parser.add_argument("question")
    else:
        parser.add_argument("question")
        parser.add_argument("--mode", choices=("dense", "bm25", "hybrid"), default="dense")
        parser.add_argument("--top-k", type=_positive_int, default=5)
        parser.add_argument("--rerank", action="store_true", help="apply cross-encoder reranking")
        parser.add_argument("--candidate-k", type=_positive_int, default=DEFAULT_CANDIDATE_K)
        parser.add_argument("--specification", help="exact specification ID, e.g. 'TS 24.501'")
        parser.add_argument("--dense-candidates", type=_positive_int, default=DEFAULT_CANDIDATES)
        parser.add_argument("--bm25-candidates", type=_positive_int, default=DEFAULT_CANDIDATES)
        parser.add_argument("--rrf-constant", type=_positive_int, default=DEFAULT_RRF_CONSTANT)
        routing = parser.add_mutually_exclusive_group()
        routing.add_argument("--route", action="store_true", help="route using Groq before search")
        routing.add_argument("--no-route", dest="route", action="store_false")
        parser.set_defaults(route=command == "ask")
        if command == "ask":
            parser.add_argument("--context-tokens", type=_positive_int)
            parser.add_argument("--max-generation-tokens", type=_positive_int)
    args = parser.parse_args(argv)

    try:
        if command == "index":
            _index(args.files, args.batch_size)
        elif command == "route":
            result = route_question(args.question)
            print(
                json.dumps({"question": args.question, **result.model_dump()}, ensure_ascii=False)
            )
        elif command == "ask":
            answer, _, _ = ask_question(args)
            print(json.dumps(answer, ensure_ascii=False, indent=2))
        else:
            print(json.dumps(_search(args), ensure_ascii=False, indent=2))
    except (
        OSError,
        ValueError,
        RuntimeError,
        UnexpectedResponse,
        ResponseHandlingException,
    ) as exc:
        parser.error(str(exc))
