# 5G-RAG

Phase 1 ingests official 3GPP Word specifications into structured sections and chunks.
Phase 2 embeds those chunks and searches them with local Qdrant. Phase 3 adds BM25 and hybrid search.
Phase 4 adds optional cross-encoder reranking.
Phase 5 adds optional query routing through GroqCloud.
Phase 6 adds evidence-grounded answers and resolved citations.
Phase 7 adds a local React chat interface and a FastAPI adapter for the existing pipeline.
The corpus uses two Release 18 editions, **TS 23.501 V18.12.0** for 5G architecture and
**TS 24.501 V18.14.0** for the NAS protocol.

## Run the web app

The web app uses React, TypeScript, Vite, Tailwind CSS, Lucide icons, and React Markdown with
GitHub-flavored Markdown tables. The browser sends each question to FastAPI, which calls the same
routing, retrieval, reranking, generation, and citation validation functions as the CLI.

Install Python dependencies from the repository root. Keep the existing indexed Qdrant collection
and processed chunks. If this is a fresh checkout, follow the corpus setup below first.

```bash
uv sync --locked
docker compose up -d
uv run --locked uvicorn src.api:app --reload
```

Set `GROQ_API_KEY` in the repository root `.env`. Start the backend from the repository root so it
can read that file and the processed corpus. `FRONTEND_ORIGINS` is a comma-separated CORS allowlist.
The defaults include `localhost` and `127.0.0.1` on ports `5173` and `4173`.

In a second terminal, use Node.js 22.12 or later (Node.js 20.19+ also works).

```bash
cd frontend
npm ci
npm run dev
```

Open `http://localhost:5173`. The frontend uses `http://127.0.0.1:8000` by default. To change it,
copy `frontend/.env.example` to `frontend/.env.local` and set `VITE_API_URL` to the backend origin.
The browser only needs the backend URL. Groq credentials belong in the repository root `.env`.

| Endpoint | Purpose |
| --- | --- |
| `GET /api/health` | Checks Qdrant connectivity and collection existence, processed chunk availability, and whether Groq is configured. It makes no Groq request. |
| `POST /api/chat` | Returns the answer, the specification route and rationale, ranked passages and scores, and exact passages for the cited sources. |
| `POST /api/search` | Returns ranked chunks using the same retrieval options. Automatic routing is off by default for this endpoint. |

FastAPI serves interactive API documentation at `http://127.0.0.1:8000/docs`. Both POST endpoints
accept `question`, `retrieval_mode`, `automatic_routing`, `rerank`, `specification`, `candidate_k`,
and `top_k`. The question limit is 2,000 characters, candidate count can be 1–50, and final top-k
can be 1–20. With reranking on, candidate count must be at least final top-k. An explicit
specification overrides automatic routing.

**Normal mode** uses hybrid retrieval, automatic specification routing, and cross-encoder reranking,
with 20 candidates and 5 final results. Try “What are the responsibilities of the AMF?” or “What
is the purpose of timer T3510?” The first request can take longer if model weights are uncached.

**Research Mode** is available under Settings. Choose dense, BM25, or hybrid retrieval, select
automatic routing, either specification, or both, and adjust reranking and result counts. The active
configuration is visible while Research Mode is on. Saved research settings are shared across
conversations. Turning it off restores normal defaults for new questions.

Click an inline citation or expand **Sources** to inspect or copy a reference with the exact
specification, release, version, section, chunk ID, and retrieved passage. Expand **How this answer
was generated** to see routing rationale, fallback status, and available scores. Conversations are
stored in this browser and can be switched, deleted individually, or cleared together. Each question
is evaluated independently. History stays on this browser and can be lost if site data is cleared.

The frontend gives a pending request up to two minutes. The first cross-encoder download may exceed
that window. Once the backend has finished loading the model, retry the question. To try the app
while the reranker is unavailable, disable reranking in Research Mode and submit a new question.
The local service status checks Groq configuration only. Actual Groq access and rate limits are
reported when a request runs. For the existing grounding limitations, see the answer section below.

```bash
npm --prefix frontend test
npm --prefix frontend run build
```

## Install and run

From the repository root, use [uv](https://docs.astral.sh/uv/) with the pinned Python 3.12 version.

```bash
uv sync --locked
uv run --locked main.py data/raw/23501-ic0.docx \
  --expect-specification 'TS 23.501' --expect-version 18.12.0 --expect-release 18
uv run --locked main.py data/raw/24501-ie0.docx \
  --expect-specification 'TS 24.501' --expect-version 18.14.0 --expect-release 18
```

Place the official `.docx` in `data/raw/`. The command reads the identifier, version, and release from
the document cover. The optional `--expect-*` arguments check that the cover matches the intended
edition before anything is exported. The CLI takes one file per invocation. To add another
specification later, pass its DOCX and expected edition to the same command. Output names include
the edition, so exports from separate specifications can coexist.

The default output directory is `data/processed/`. Use `--output-dir` to change it. Each run writes a
`*-sections.json` file and a `*-chunks.json` file. The raw documents and exports are ignored by Git.

## Index and search with Docker

```bash
cp .env.example .env  # Optional. The CLI uses the example values by default.
docker compose up -d qdrant
curl --fail http://127.0.0.1:6333/readyz
uv run --locked main.py index --batch-size 8
uv run --locked main.py search 'What does the AMF do in the 5G core?' --top-k 5
uv run --locked main.py search 'Which information elements are in REGISTRATION REQUEST?' \
  --top-k 5 --specification 'TS 24.501'
```

`QDRANT_URL` and `QDRANT_COLLECTION` in the environment override `.env`. Compose exposes the REST
API on localhost and stores the collection in a named volume that persists across restarts.
`index` uses every `*-chunks.json` in `data/processed/` by default. Pass explicit files to select the
inputs for a run. The command reports elapsed time, counts by edition, and how many points it
embedded, updated, or skipped.

The first command that uses dense retrieval downloads BAAI/bge-m3 to the Hugging Face cache.
Indexing and search run the same model locally with automatic CPU or GPU selection. The vector
index uses normalized dense embeddings of the section title and chunk text.

Point IDs are stable across reruns, and unchanged embedding inputs reuse their stored vectors.
Indexing retains points absent from a new export. A collection with an incompatible vector
configuration produces an error. On limited hardware, use a smaller `--batch-size` to reduce peak
memory. The CLI reports an error if a text exceeds the model's token limit.

## Finish the dense index on Kaggle

The transfer uses the same model revision, input text, and normalization as the local index.
The local Qdrant job can continue while the GPU notebook runs.

1. Export pending TS 24.501 chunks to `data/processed/kaggle-input.zip` while TS 23.501 indexes
   locally. Omit the specification filter to export pending chunks from both editions.

   ```bash
   uv run --locked python -m src.retrieval.vector_transfer export \
     data/processed/kaggle-input.zip --specification 'TS 24.501'
   ```

2. Import [the notebook](evaluation/kaggle_embeddings.ipynb) into Kaggle. Attach a private dataset
   containing the input ZIP, select a GPU accelerator, enable internet, and run the cells. Download
   `kaggle-vectors.zip` from the output and save it in `data/processed/`.
3. Run the first command to validate the archive and the second to import. Keep Qdrant and local
   TS 23.501 indexing running. The import skips current vectors saved by the local job and reports
   coverage for both editions.

   ```bash
   uv run --locked python -m src.retrieval.vector_transfer import \
     data/processed/kaggle-vectors.zip --validate-only
   uv run --locked python -m src.retrieval.vector_transfer import data/processed/kaggle-vectors.zip
   ```

4. After both editions reach full coverage, run the Phase 3 comparison in the validation section.

For the existing local CPU environment, the `.cache/cpu-validation/bin/python` executable can
replace `uv run --locked python` in these commands.

## Retrieval modes

```bash
uv run --locked main.py search 'T3510' --mode bm25 --specification 'TS 24.501'
uv run --locked main.py search 'What does the AMF do in the 5G core?' --mode dense
uv run --locked main.py search 'How is S-NSSAI used for network slicing?' --mode hybrid \
  --top-k 5 --dense-candidates 20 --bm25-candidates 20 --rrf-constant 60
```

All modes return ranked JSON with the original chunk text and source metadata. `--mode dense` is
the default, and `score` is cosine similarity. BM25 builds a keyword index once per process from
the `*-chunks.json` files, using section titles, section numbers, and chunk text. It works with
the local exports alone and scores only chunks with a matching token. Tokenization handles
identifiers such as `T3510`, `5GMM`, `8.2.6.1`, and `#22`. NAS message names remain sequences of
searchable words. BM25 uses corpus-wide term statistics when the results are filtered.

Hybrid search applies reciprocal rank fusion to the two candidate lists. For each method's
one-based rank `r`, the chunk gets `1 / (constant + r)`. It adds those contributions by chunk ID
and returns the top `--top-k` chunks. Hybrid `score` is the fused value. `dense_score`, `dense_rank`,
`bm25_score`, and `bm25_rank` retain each method's contribution, with `null` for missing candidates.
The optional `--specification` filter applies to each mode before it selects its top results.
Scores have different scales across the three modes.

## Cross-encoder reranking

```bash
uv run --locked main.py search 'What are the responsibilities of AMF?' \
  --mode hybrid --rerank --candidate-k 20 --top-k 5
```

Use `--rerank` with any of `dense`, `bm25`, or `hybrid`. `--candidate-k` sets the number of
retrieved chunks sent to the reranker and must be at least `--top-k`. Hybrid forms this pool from
its fused candidates, so increase the per-method candidate limits if their union is too small.
The original `score` and any individual BM25 or dense fields stay in the result. Each reranked
hit also includes its one-based `retrieval_rank`, raw `reranker_score`, and one-based `rerank_rank`.

The first use downloads the model through the existing Sentence Transformers installation.
Device selection is automatic. Configure the model with environment variables or `.env`.

| Variable | Default |
|---|---|
| `RERANK_MODEL` | `BAAI/bge-reranker-v2-m3` |
| `RERANK_MAX_LENGTH` | `1024` tokens per question-passage pair |
| `RERANK_BATCH_SIZE` | `4` pairs per batch |

The cross-encoder scores each question with the passage title and text. Long inputs can be
truncated for scoring, while the returned source text remains complete. Reranking can only
promote chunks already in its candidate pool. Smaller pools reduce CPU cost.

## Automatic query routing

Copy `.env.example` to `.env` if you do not already have a local `.env` file. Set `GROQ_API_KEY`
from your GroqCloud account and keep `GROQ_MODEL=openai/gpt-oss-120b`. Environment values override
`.env`. The `.env` file is ignored by Git.

```bash
uv run --locked main.py route 'What is the role of the UPF?'
uv run --locked main.py search 'What is the role of the UPF?' --route --mode hybrid
uv run --locked main.py search 'Which IEs are in REGISTRATION REQUEST?' \
  --route --mode hybrid --rerank --candidate-k 20 --top-k 5
uv run --locked main.py search 'What is the role of the UPF?' --no-route --mode hybrid
```

Groq receives the question for classification. The returned route selects `TS 23.501`,
`TS 24.501`, or both before dense or BM25 retrieval. Hybrid applies the same filter to both
retrievers before RRF. Cross-encoder reranking runs after retrieval. An explicit `--specification`
filter takes precedence and skips the API call.

Routing is opt-in. A routed search wraps the existing hits in a JSON object with the original
question, retrieval mode, selected specification filter, and routing diagnostics. Searches
without routing retain the original JSON array. The `route` command runs classification alone.

The router reuses one Groq client per process and sends at most one request per routed question.
It uses JSON Object Mode followed by Pydantic validation, with temperature zero, low reasoning
effort, a 384-token completion cap, a 10-second timeout, and zero retries. A confidence below
0.75, malformed output, rate limiting, authentication failure, service error, or timeout searches
both specifications and records a reason code. A missing `GROQ_API_KEY` produces a configuration
error before any API request. Confidence is the model's self-assessment.

## Ask a question with citations

`ask` follows this pipeline. **Question → Groq router → specification filter → retrieval → RRF
for hybrid → optional cross-encoder reranking → evidence context → Groq answer → citation validation.**
It shares the `GROQ_API_KEY` and GPT-OSS 120B client described above. Routing is on by default
for `ask`. Use `--no-route` to search the full corpus or `--specification` to set the scope manually.
`search` and `route` remain available for retrieval-only and classification-only work.

```bash
uv run --locked main.py ask 'What responsibilities does TS 23.501 clause 6.2.1 assign to the AMF?' \
  --mode hybrid --top-k 5
uv run --locked main.py ask 'What is the normal duration of T3510?' --specification 'TS 24.501' \
  --mode hybrid --rerank --candidate-k 20 --top-k 5 --max-generation-tokens 512
```

`--context-tokens` overrides `RAG_CONTEXT_TOKENS` (default `2400`). The limit applies to the
serialized question, passage text, and source metadata. It uses the GPT-OSS Harmony tokenizer.
System instructions and provider framing are additional tokens. The first use can fetch the
public tokenizer tables. The builder keeps whole passages in retrieval order, skips identical
passages and oversized chunks, and assigns source IDs only to the evidence sent to Groq.

`--max-generation-tokens` overrides `GROQ_MAX_GENERATION_TOKENS` (default `512`). Answering uses a
single JSON Object Mode request with temperature zero, low reasoning effort, and zero retries.
The cap includes the model's reasoning tokens. When routing is enabled, classification is a
separate request. Groq receives the question and the selected evidence for answering.
If routing encounters a rate limit, authentication failure, or unavailable model, `ask` skips
the second Groq call and reports the failure.

The JSON response includes the question, route, retrieval mode, generated answer, and `citations`.
Each inline marker such as `[S1]` resolves to the recorded specification, release, version, section
number and title, and chunk ID. For example, an AMF answer can resolve `[S1]` to TS 23.501,
Release 18, version 18.12.0, clause 6.2.1. Citations list only the sources used in the answer.

If no evidence fits, answering reports insufficient evidence without calling Groq. When the
model finds only partial support, the answer can retain the supported text and its citations
alongside an insufficiency notice. Invalid identifiers, uncited answer blocks, malformed output,
and API errors suppress the draft and return a fallback reason. Citation validation checks source
identifiers and requires a citation in each answer block. Whether each claim follows from the
quoted evidence still requires review. Retrieval and the token budget can also leave out relevant
parts of a clause. Increase `--top-k` or `--context-tokens` when you need broader coverage.

The live evaluation records the following examples. Answers are summarized here.

| Question | Answer and source |
| --- | --- |
| What responsibilities does clause 6.2.1 assign to the AMF? | The AMF uses N14 for AMF reallocation and AMF-to-AMF information transfer. TS 23.501 §6.2.1. |
| What is the normal T3510 duration and what starts it? | 15 seconds. The UE starts it when it sends a REGISTRATION REQUEST. TS 24.501 §10.2. |
| Who sends and receives REGISTRATION REQUEST? | The UE sends it to the AMF. TS 24.501 §8.2.6.1. |
| What IP address is assigned to the AMF in my private test deployment? | The retrieved evidence is insufficient. |

Manual review found that the AMF answer preserved optional wording but covered only the part of
§6.2.1 that fit the evaluation budget. The model did not flag that answer as partial. The timer
and message answers matched the cited text, and the deployment question produced no claims or
citations. All three cited references matched the original chunk metadata.

## Extraction and chunking

- The parser reads the main document part in the DOCX package. The supplied file uses
  `Heading1`–`Heading8` and the custom `H2` and `H6` styles. Printed identifiers determine hierarchy
  and preserve suffixes such as `4.5.2A` and annex labels such as `D.5.1`. The unnumbered Foreword
  has a JSON `null` section number. Cover material, `TOC` entries, and separate header and footer
  parts are skipped.
- Each section retains ordered paragraphs and tables. The table records include captions, grid
  column positions, spans, merges, row order, and paragraphs within cells. Parent headings without
  body blocks remain in the section export.
- Chunks are confined to one section. Prose splitting prefers paragraph boundaries and keeps whole
  words. `--max-chars` defaults to 1800 Unicode characters, and `--overlap-chars` defaults to 200.
  Overlap applies to consecutive prose chunks within the same block of prose and must be smaller
  than the target size.
- Tables that fit the target stay intact. Larger tables split between rows and repeat their caption.
  Available header rows repeat when space permits. An oversized row or unbroken token can exceed the
  target. In chunks, tables use pipe-delimited columns with escaped in-cell line breaks. The sections
  JSON retains the structured cell text and layout metadata.
- Each chunk includes the cover metadata, section number and title, section occurrence, and a
  one-based chunk index. IDs are deterministic for the same source and settings. The occurrence
  distinguishes separate headings that share a printed number.

## Validation

```bash
uv run --locked pytest
uv run --locked ruff check .
uv run --locked ruff format --check .
```

The tests generate small Word XML fixtures for heading hierarchy, metadata validation, contents
exclusion, native and nested tables, chunk boundaries, overlap, IDs, and CLI exports. Retrieval
unit tests mock the model and Qdrant and cover technical tokenization, match-only BM25, filtering,
and RRF.
Reranking tests mock CrossEncoder inference and check ranks, scores, and preservation of the
retrieved candidates.
Routing unit tests mock Groq. The live routing benchmark sends the manually labelled questions
in `evaluation/routing_questions.json` to GroqCloud, once per evaluated question.

```bash
uv run --locked python -m evaluation.compare_routing --mode hybrid --top-k 5 \
  > data/processed/routing-comparison.json
```

The benchmark records routing accuracy, specification-set accuracy, mean clause precision and
recall, out-of-scope specification hits, routing latency, fallback frequency, and API requests
attempted. Precision and recall use unique clauses and the supplied relevance labels. The labels
are a small, non-exhaustive reference set. Specification-set accuracy checks whether the top
results contain exactly the labelled source specifications. Cases without evidence labels are
excluded from these retrieval metrics. The benchmark stops if Groq rejects the configuration,
rate-limits the request, or reports an unavailable model.

Run the small live answer evaluation to save the results, actual evidence, and retrieval hits in
`data/processed/answer-evaluation.json` for manual review. It uses routed hybrid retrieval with a
900-token context budget and reranking off. Use the Groq key and a ready local index. The command
saves each case as it finishes.

```bash
uv run --locked python -m evaluation.evaluate_answers
```

Once Qdrant has both complete editions, compare all three modes on the same six questions.

```bash
uv run --locked python -m evaluation.compare_retrieval --top-k 5 \
  > data/processed/retrieval-comparison.json
```

The report records dense coverage before and after the run, plus the ranked sections, metadata,
original text, and scores for each mode. The question set covers AMF responsibilities, a NAS
message, a clause identifier, a timer, a cause code, and network slicing across both specifications.

Add reranking to the same comparison to record the three baseline and three reranked lists.

```bash
uv run --locked python -m evaluation.compare_retrieval --rerank --candidate-k 20 --top-k 5 \
  > data/processed/reranking-comparison.json
```

The supplied TS 24.501 V18.14.0 source has SHA-256
`69fea453ed28e30d987140639ce698ee6acd90832ae1f9b8095d51727ee366d3`. The exported headings,
paragraphs, and 542 body tables with 10 nested tables were compared with the source Word XML.
With the default settings, this edition contains 1,373 sections and 3,987 chunks. Fourteen of those
chunks exceed the 1,800-character target. The source uses the clause number `8.2.6.35` twice. Both
occurrences are preserved and have distinct chunk IDs.

## Parsing limits

The parser supports 3GPP-style DOCX files with visible clause numbers and cover metadata. PDFs,
legacy `.doc` files, and other Word templates require a parser extension. Embedded diagrams and
objects are outside text extraction. Their body captions and surrounding paragraphs are retained.
The exports represent Word text as plain text, so source typography such as superscripts and
subscripts, and visual pagination, is omitted.
