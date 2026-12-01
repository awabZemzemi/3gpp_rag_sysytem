"""HTTP access to the same retrieval and answer pipeline used by the CLI."""

import logging
import os
from argparse import Namespace
from collections.abc import Awaitable, Callable
from contextlib import closing
from pathlib import Path
from typing import Annotated, Literal, Self

from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, Response
from pydantic import BaseModel, ConfigDict, Field, StringConstraints, model_validator
from qdrant_client import QdrantClient
from qdrant_client.http.exceptions import ResponseHandlingException, UnexpectedResponse

from src.generation.answer import AnswerResult
from src.generation.context import Passage
from src.groq_client import GroqConfigurationError, groq_configured
from src.ingestion.schemas import Chunk
from src.retrieval import cli
from src.retrieval.hybrid import DEFAULT_CANDIDATES, DEFAULT_RRF_CONSTANT
from src.retrieval.router import ROUTE_SPECIFICATIONS, FallbackReason, Route
from src.retrieval.vector_store import CollectionConfigurationError

type RetrievalMode = Literal["dense", "bm25", "hybrid"]
type SpecificationFilter = Literal["TS 23.501", "TS 24.501"]

DEFAULT_ORIGINS = (
    "http://localhost:5173,http://127.0.0.1:5173,http://localhost:4173,http://127.0.0.1:4173"
)
logger = logging.getLogger(__name__)

load_dotenv(Path(".env"), override=False)
app = FastAPI(title="5G Spec Assistant API", version="0.1.0")


class SearchRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    question: Annotated[
        str, StringConstraints(strip_whitespace=False, min_length=1, max_length=2000)
    ]
    retrieval_mode: RetrievalMode = "hybrid"
    automatic_routing: bool = Field(default=False, strict=True)
    rerank: bool = Field(default=True, strict=True)
    specification: SpecificationFilter | None = None
    candidate_k: int = Field(default=20, ge=1, le=50, strict=True)
    top_k: int = Field(default=5, ge=1, le=20, strict=True)

    @model_validator(mode="after")
    def validate_candidate_count(self) -> Self:
        if not self.question.strip():
            raise ValueError("Question must contain text.")
        if self.rerank and self.candidate_k < self.top_k:
            raise ValueError("Candidate count must be at least top-k when reranking.")
        return self

    def pipeline_args(self) -> Namespace:
        pool = max(DEFAULT_CANDIDATES, self.candidate_k if self.rerank else self.top_k)
        return Namespace(
            question=self.question,
            mode=self.retrieval_mode,
            route=self.automatic_routing,
            rerank=self.rerank,
            specification=self.specification,
            candidate_k=self.candidate_k,
            top_k=self.top_k,
            dense_candidates=pool,
            bm25_candidates=pool,
            rrf_constant=DEFAULT_RRF_CONSTANT,
            context_tokens=None,
            max_generation_tokens=None,
        )


class ChatRequest(SearchRequest):
    automatic_routing: bool = Field(default=True, strict=True)


class RankedChunk(Chunk):
    score: float
    dense_score: float | None = None
    dense_rank: int | None = None
    bm25_score: float | None = None
    bm25_rank: int | None = None
    retrieval_rank: int | None = None
    reranker_score: float | None = None
    rerank_rank: int | None = None


class RoutingDetails(BaseModel):
    route: Route
    rationale: str
    source: Literal["groq", "manual"]
    confidence: float | None
    fallback_used: bool
    fallback_reason: FallbackReason | None


class SearchResponse(BaseModel):
    question: str
    selected_route: Route
    routing: RoutingDetails | None
    specification_filter: SpecificationFilter | None
    retrieval_mode: RetrievalMode
    rerank: bool
    results: list[RankedChunk]


class ChatResponse(SearchResponse, AnswerResult):
    citations: list[Passage]


class HealthResponse(BaseModel):
    backend: Literal["available"] = "available"
    qdrant: Literal["ready", "collection_missing", "unavailable"]
    groq: Literal["configured", "unconfigured"]
    bm25: Literal["ready", "chunks_missing"]


@app.get("/api/health")
def health() -> HealthResponse:
    url = os.getenv("QDRANT_URL", "http://127.0.0.1:6333")
    collection = os.getenv("QDRANT_COLLECTION", "3gpp_5g_chunks")
    try:
        with closing(QdrantClient(url=url, timeout=2, check_compatibility=False)) as client:
            qdrant = "ready" if client.collection_exists(collection) else "collection_missing"
    except (ResponseHandlingException, UnexpectedResponse, OSError, ValueError):
        qdrant = "unavailable"
    return HealthResponse(
        qdrant=qdrant,
        groq="configured" if groq_configured() else "unconfigured",
        bm25="ready" if any(cli.PROCESSED_DIR.glob("*-chunks.json")) else "chunks_missing",
    )


def _describe_retrieval(data: dict, rerank: bool) -> dict:
    routing = data["routing"]
    if routing is None:
        selected = data["specification_filter"]
        route = next(route for route, spec in ROUTE_SPECIFICATIONS.items() if spec == selected)
        routing = RoutingDetails(
            route=route,
            rationale=(
                "Used the explicit specification filter."
                if selected
                else "Automatic routing is off. Searched both specifications."
            ),
            source="manual",
            confidence=None,
            fallback_used=False,
            fallback_reason=None,
        ).model_dump()
    return data | {"routing": routing, "selected_route": routing["route"], "rerank": rerank}


@app.post("/api/search")
def search(body: SearchRequest) -> SearchResponse:
    data = cli.retrieve_question(body.pipeline_args())
    return SearchResponse.model_validate(_describe_retrieval(data, body.rerank))


@app.post("/api/chat")
def chat(body: ChatRequest) -> ChatResponse:
    answer, hits, context = cli.ask_question(body.pipeline_args())
    citations = [context.sources[ref["source_id"]] for ref in answer["citations"]]
    return ChatResponse.model_validate(
        _describe_retrieval(answer, body.rerank) | {"citations": citations, "results": hits}
    )


def _error(status: int, code: str, message: str) -> JSONResponse:
    return JSONResponse(status_code=status, content={"code": code, "message": message})


@app.exception_handler(RequestValidationError)
async def invalid_request(_request: Request, exc: RequestValidationError) -> JSONResponse:
    error = exc.errors()[0]
    if error["type"] == "value_error" and error["loc"] == ("body",):
        return _error(422, "invalid_request", "Candidate count must be at least final top-k.")
    loc = error["loc"]
    field = loc[1] if len(loc) > 1 and error["type"] != "extra_forbidden" else None
    message = f"Check the value for {field}." if isinstance(field, str) else "Check the request."
    return _error(422, "invalid_request", message)


@app.exception_handler(ResponseHandlingException)
@app.exception_handler(UnexpectedResponse)
async def qdrant_unavailable(_request: Request, _exc: Exception) -> JSONResponse:
    return _error(503, "qdrant_unavailable", "Qdrant is unavailable. Check the local container.")


@app.exception_handler(CollectionConfigurationError)
async def collection_unavailable(_request: Request, _exc: Exception) -> JSONResponse:
    return _error(503, "collection_unavailable", "The configured Qdrant collection is not ready.")


@app.exception_handler(GroqConfigurationError)
async def groq_unconfigured(_request: Request, _exc: Exception) -> JSONResponse:
    return _error(503, "groq_unconfigured", "Configure Groq in the backend environment.")


@app.middleware("http")
async def safe_errors(
    request: Request, call_next: Callable[[Request], Awaitable[Response]]
) -> Response:
    try:
        return await call_next(request)
    except Exception as exc:
        logger.error("RAG request failed (%s)", type(exc).__name__)
        return _error(
            500, "pipeline_error", "The backend could not process the request. Check its logs."
        )


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        origin.strip()
        for origin in os.getenv("FRONTEND_ORIGINS", DEFAULT_ORIGINS).split(",")
        if origin.strip()
    ],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)
