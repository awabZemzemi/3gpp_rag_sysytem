# 5G Spec Assistant

A retrieval-augmented generation (RAG) app that answers questions about 3GPP Release 18 and shows the exact clauses behind its answers. Ask about 5G core architecture, NAS messages, timers, or cause codes in English or French. Answers are written in English and link back to the retrieved passages.

The project indexes **6,020 passages** from two 3GPP specifications and includes a React chat interface, a FastAPI backend, a Python CLI, and an evaluation dashboard built from a frozen 33-question benchmark.

[Benchmark results](#benchmark-results) · [Run locally](#run-locally)

## How it works

![System architecture showing how 3GPP documents feed search and how the React frontend receives cited answers from FastAPI through its routing and ranking layers.](docs/system-architecture.svg)

1. **Ingest the specifications.** The DOCX parser extracts numbered clauses and tables. It splits content within clause boundaries and assigns stable chunk IDs that retain the specification, release, version, and clause number.
2. **Choose the search scope.** The optional Groq router selects the architecture specification, the NAS specification, or both. Low-confidence routing falls back to both.
3. **Retrieve and rerank evidence.** BM25 handles exact terms such as `T3510`, while BGE-M3 embeddings in Qdrant support semantic search. Hybrid search combines the rankings with reciprocal rank fusion. An optional BGE cross-encoder reranks the candidates.
4. **Generate a cited answer.** The backend sends the question and selected passages to GPT-OSS 120B via Groq. It checks inline citations against the supplied passages and can flag partial or insufficient evidence.

In the web app, click a citation to open its source passage. **Research Mode** exposes retrieval mode, specification scope, reranking, and result counts. The **Evaluation** page shows saved benchmark results and per-question evidence and runs without the backend.

## Benchmark results

The frozen v1.0 benchmark covers 30 answerable questions and 3 outside-corpus questions. The table shows section-level retrieval metrics over the 30 answerable cases, using the benchmark's labeled specification scope.

| Retrieval | Recall@5 | MRR@5 | nDCG@5 |
| --- | ---: | ---: | ---: |
| Dense | 0.478 | 0.683 | 0.558 |
| Dense + reranking | 0.536 | 0.775 | 0.650 |
| BM25 | 0.486 | 0.644 | 0.539 |
| BM25 + reranking | 0.564 | 0.822 | 0.680 |
| Hybrid | 0.528 | 0.784 | 0.639 |
| **Hybrid + reranking** | **0.578** | **0.825** | **0.694** |

- Reranking raised hybrid Recall@5 by **5.0 percentage points** and lowered nDCG@5 on **6 of 30** individual questions.
- Automatic routing classified **24 of 30** questions correctly. In the matched routing comparison, it yielded **50.6% Recall@5** versus **52.8%** when searching both specifications.
- Human review gave the saved answers **38/60 correctness points (63.3%)**, including **14 fully correct answers**. All **3 outside-corpus cases** passed abstention review. Cross-specification questions scored **7/20** and were the weakest group.

These results reflect a small set of manually judged questions on two editions. Citation validation checks passage IDs and citation placement. The human review assesses whether the passages actually support the claims.

[Frozen questions](evaluation/dataset/questions-v1.json) · [Relevance judgments and reference answers](evaluation/dataset/ground-truth-v1.json) · [Full evaluation report](evaluation/results-kaggle/evaluation_report_draft.md) · [Comparison CSV](evaluation/results-kaggle/comparison.csv)

## Run locally

You need Python 3.12 with [uv](https://docs.astral.sh/uv/), Docker with Compose, and Node.js 22.12+ (or 20.19+ in the 20.x series). Chat and automatic routing require a [Groq API key](https://console.groq.com/keys). Local retrieval without automatic routing works without a key.

### 1. Prepare the corpus

From the repository root, extract the DOCX files from the two 3GPP archives into `data/raw/`.

| Release 18 edition | Subject | Archive | Expected file |
| --- | --- | --- | --- |
| TS 23.501 V18.12.0 | 5G system architecture | [23501-ic0.zip](https://www.3gpp.org/ftp/Specs/archive/23_series/23.501/23501-ic0.zip) | `23501-ic0.docx` |
| TS 24.501 V18.14.0 | 5G Non-Access Stratum (NAS) protocol | [24501-ie0.zip](https://www.3gpp.org/ftp/Specs/archive/24_series/24.501/24501-ie0.zip) | `24501-ie0.docx` |

```bash
uv sync --locked
uv run --locked main.py data/raw/23501-ic0.docx \
  --expect-specification 'TS 23.501' --expect-version 18.12.0 --expect-release 18
uv run --locked main.py data/raw/24501-ie0.docx \
  --expect-specification 'TS 24.501' --expect-version 18.14.0 --expect-release 18
```

Each command validates the document cover and writes section and chunk JSON to `data/processed/`. Git ignores the source DOCX files and processed exports. A quick way to confirm the corpus works is to run a BM25 search, which only needs the processed chunks.

```bash
uv run --locked main.py search 'T3510' --mode bm25 --specification 'TS 24.501'
```

### 2. Index the chunks and start the API

Copy [`.env.example`](.env.example) to `.env` if you do not have one and set `GROQ_API_KEY` there for chat. Start Qdrant and wait for the readiness check to succeed before indexing.

```bash
docker compose up -d qdrant
curl --fail http://127.0.0.1:6333/readyz
uv run --locked main.py index --batch-size 8
uv run --locked uvicorn src.api:app --reload
```

Qdrant persists its data in a Docker volume. The first dense indexing run downloads `BAAI/bge-m3`, and the first reranked request downloads `BAAI/bge-reranker-v2-m3`. Both models run locally on CPU or GPU. CPU reranking can take tens of seconds per question. Turn it off in **Research Mode** for faster iteration.

### 3. Start the web app

In a second terminal at the repository root, run the following and open [localhost:5173](http://localhost:5173).

```bash
npm --prefix frontend ci
npm --prefix frontend run dev
```

Try **“What is the normal duration of T3510 and what starts it?”** or **“What are the responsibilities of the AMF?”** With only the frontend running, open [the evaluation dashboard](http://localhost:5173/#evaluation) to explore the saved results.

The web app defaults to `http://127.0.0.1:8000`. To point it at another API, copy [`frontend/.env.example`](frontend/.env.example) to `frontend/.env.local` and set `VITE_API_URL`. Set `FRONTEND_ORIGINS` in the backend `.env` if the frontend runs on a custom origin.

## CLI and API

```bash
uv run --locked main.py search 'How is S-NSSAI used for network slicing?' --mode hybrid
uv run --locked main.py ask 'What starts timer T3510?' \
  --mode hybrid --rerank --specification 'TS 24.501'
```

| Endpoint | What it returns |
| --- | --- |
| `GET /api/health` | Qdrant, processed chunk, and Groq configuration status |
| `POST /api/search` | Ranked passages and available retrieval scores |
| `POST /api/chat` | A cited answer, retrieved passages, and routing diagnostics |

Both POST endpoints take `question` plus optional retrieval settings. An explicit `specification` overrides automatic routing. Interactive request and response schemas are available at [FastAPI /docs](http://127.0.0.1:8000/docs).

## Repository layout

| Path | Purpose |
| --- | --- |
| [`main.py`](main.py) | DOCX ingestion and the `index`, `search`, `route`, and `ask` commands |
| [`src/ingestion/`](src/ingestion/) | Clause and table extraction, chunking, and data models |
| [`src/retrieval/`](src/retrieval/) | Dense and BM25 retrieval, fusion, reranking, and routing |
| [`src/generation/`](src/generation/) | Evidence context, answer generation, and citation validation |
| [`src/api.py`](src/api.py) | FastAPI endpoints shared by the frontend and API clients |
| [`frontend/`](frontend/) | React and TypeScript chat and evaluation dashboard |
| [`evaluation/`](evaluation/) | Frozen dataset, benchmark scripts, and saved results |
| [`tests/`](tests/) | Backend tests |

## Tests and evaluation

The automated tests use fixtures and mocks for services. Run them from the repository root.

```bash
uv run --locked pytest
uv run --locked ruff check .
uv run --locked ruff format --check .
npm --prefix frontend test
npm --prefix frontend run build
uv run --locked python frontend/scripts/export_evaluation.py --check
```

On Linux, macOS, or WSL, index both editions and configure Groq before starting a fresh benchmark in a separate output directory. Resume an interrupted run by adding `--resume` and reusing its output path.

```bash
uv run --locked python -m evaluation.run_benchmark \
  --stage all --output evaluation/runs/local
```

The parser uses DOCX text and tables. Embedded diagrams, source typography, and page layout fall outside its extraction scope. Answers may miss relevant material when retrieval or the context budget omits a clause, especially when the question spans both specifications.
