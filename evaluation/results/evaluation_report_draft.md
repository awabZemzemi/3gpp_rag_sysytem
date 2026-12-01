# Phase 9 evaluation report — benchmark v1.0
Last derived from checkpoints at `2026-12-01T01:48:41.837861+00:00`.
Dataset verified. 33 unique questions, 6,020 frozen chunks, 30 answerable cases and three outside-corpus cases.
## Progress
| Configuration | Cases | Candidate Recall@20 | Recall@5 | MRR@5 | nDCG@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| dense | 30/30 | 0.6194 | 0.4778 | 0.6833 | 0.5582 |
| dense_reranked | 1/30 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| bm25 | 30/30 | 0.6500 | 0.4861 | 0.6439 | 0.5390 |
| bm25_reranked | 1/30 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| hybrid | 30/30 | 0.6694 | 0.5278 | 0.7844 | 0.6391 |
| hybrid_reranked | 1/30 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |

Automatic routing decisions: **30/30**. Accuracy 0.8000, macro F1 0.8027, fallbacks 0. Matched routing retrieval comparisons: **1/30**.

Production generation: **33/33**. Outside-corpus cases: **3/3**. Exact refusals among executed negative cases: **3/3**.

## Reranking
- dense: 1 matched, 1 improved, 0 unchanged, 0 reduced section nDCG@5. Per-question movements are in the retrieval metrics JSON.
- bm25: 1 matched, 1 improved, 0 unchanged, 0 reduced section nDCG@5. Per-question movements are in the retrieval metrics JSON.
- hybrid: 1 matched, 1 improved, 0 unchanged, 0 reduced section nDCG@5. Per-question movements are in the retrieval metrics JSON.

## Retrieval under different routing scopes

| Scope | Matched cases | Recall@5 | Recall@10 | MRR@5 |
| --- | ---: | ---: | ---: | ---: |
| no_routing | 1 | 1.0000 | 1.0000 | 1.0000 |
| oracle | 1 | 1.0000 | 1.0000 | 1.0000 |
| automatic | 1 | 0.5000 | 0.5000 | 1.0000 |

## Recorded answers

| Case | Effective route | Evidence tokens | Citations | Exact refusal |
| --- | --- | ---: | ---: | --- |
| A01 | TS_23_501 | 2143 | 1 | — |
| A02 | TS_23_501 | 2319 | 1 | — |
| A03 | TS_23_501 | 2297 | 1 | — |
| A04 | TS_23_501 | 2190 | 2 | — |
| A05 | TS_24_501 | 1968 | 1 | — |
| A06 | TS_24_501 | 2341 | 1 | — |
| A07 | TS_23_501 | 2037 | 1 | — |
| A08 | TS_23_501 | 1666 | 1 | — |
| A09 | TS_23_501 | 2001 | 0 | — |
| A10 | TS_23_501 | 1880 | 1 | — |
| B01 | TS_24_501 | 2175 | 3 | — |
| B02 | TS_24_501 | 2200 | 3 | — |
| B03 | TS_24_501 | 1749 | 3 | — |
| B04 | TS_24_501 | 1709 | 0 | — |
| B05 | TS_24_501 | 2128 | 1 | — |
| B06 | TS_24_501 | 2220 | 2 | — |
| B07 | TS_24_501 | 2349 | 2 | — |
| B08 | TS_24_501 | 2025 | 1 | — |
| B09 | TS_24_501 | 2112 | 1 | — |
| B10 | TS_24_501 | 993 | 3 | — |
| C01 | BOTH | 2389 | 0 | — |
| C02 | BOTH | 1973 | 3 | — |
| C03 | TS_24_501 | 2052 | 2 | — |
| C04 | BOTH | 2106 | 1 | — |
| C05 | TS_24_501 | 1793 | 0 | — |
| C06 | BOTH | 1993 | 0 | — |
| C07 | TS_24_501 | 2159 | 1 | — |
| C08 | BOTH | 1697 | 2 | — |
| C09 | TS_24_501 | 2125 | 1 | — |
| C10 | BOTH | 1902 | 1 | — |
| D01 | TS_24_501 | 2123 | 0 | True |
| D02 | BOTH | 2227 | 0 | True |
| D03 | BOTH | 1974 | 0 | True |

## Latency in milliseconds

| Configuration and stage | Samples | Mean | Median | p95 |
| --- | ---: | ---: | ---: | ---: |
| hybrid / embedding_ms | 30 | 499.1008 | 488.1828 | 637.9228 |
| hybrid / dense_ms | 30 | 49.9380 | 50.4595 | 67.8062 |
| hybrid / bm25_ms | 30 | 39.9587 | 27.4427 | 86.3616 |
| hybrid / fusion_ms | 30 | 0.1549 | 0.1446 | 0.2156 |
| hybrid / total_ms | 30 | 667.4845 | 650.1533 | 839.6921 |
| hybrid_reranked / rerank_ms | 1 | 90239.5968 | 90239.5968 | — |
| hybrid_reranked / total_ms | 1 | 90242.5476 | 90242.5476 | — |
| routing / routing_ms | 30 | 488.1464 | 498.1851 | 713.0721 |
| routing / provider_pacing_ms | 30 | 1836.8507 | 0.0000 | 0.0000 |
| generation / routing_ms | 33 | 472.3236 | 395.7740 | 808.5786 |
| generation / embedding_ms | 33 | 529.4313 | 517.4405 | 680.2221 |
| generation / dense_ms | 33 | 55.3431 | 53.9467 | 81.8225 |
| generation / bm25_ms | 33 | 41.9749 | 33.7640 | 96.5496 |
| generation / fusion_ms | 33 | 0.1882 | 0.1809 | 0.2648 |
| generation / rerank_ms | 33 | 43795.2626 | 41573.7406 | 59168.1905 |
| generation / context_ms | 33 | 62.7315 | 6.8974 | 516.2723 |
| generation / generation_ms | 33 | 782.6056 | 737.2287 | 1196.5844 |
| generation / total_ms | 33 | 46915.4474 | 45103.6807 | 73017.3753 |
| generation / provider_pacing_ms | 33 | 0.0000 | 0.0000 | 0.0000 |

## Method and limitations

- Distinct section identity uses specification, version, printed identifier, and title. The candidate metric deduplicates the 20 retrieved chunks. Final metrics deduplicate the first 10 chunks in rank order and use the first K resulting sections without refill.
- Grades are the maximum frozen judgment in each section. Recall and MRR include grades 1 and 2, nDCG uses exponential gains, and precision uses K as its denominator. Unjudged rows carry null in the raw data and contribute no credited gain. Recall measures coverage of the judged relevant section set.
- Retrieval scope is the benchmark oracle. Routing comparisons use matched cases and reuse identical per-question scopes. Counts can differ during an in-progress run.
- The recall denominator includes all positively judged sections, including any secondary evidence outside the oracle scope.
- Timing records are milliseconds. Dense timing excludes embedding. API pacing is recorded separately, and replayed provider completions are excluded from latency aggregates. p95 is suppressed for fewer than five observations. The reranking-only timing excludes its cached candidate retrieval.
- The human review file reserves correctness, faithfulness, semantic citation support, and semantic abstention for reviewers. Identifier/metadata validation only checks citation structure and exact chunk identity.
- Relevance judgments are sparse and manually frozen. Valid alternatives can be unjudged.

## Hardware and model configuration

See [run manifest](run.json) for CPU, device availability, library versions, preflight and model settings by session. Complete timings are in [latency metrics](aggregated/latency_metrics.json).

Charts cover completed stages.

## Files

- [Run manifest](run.json)
- [Raw dense](raw/dense.json)
- [Raw dense_reranked](raw/dense_reranked.json)
- [Raw bm25](raw/bm25.json)
- [Raw bm25_reranked](raw/bm25_reranked.json)
- [Raw hybrid](raw/hybrid.json)
- [Raw hybrid_reranked](raw/hybrid_reranked.json)
- [Raw routing](raw/routing.json)
- [Raw generation](raw/generation.json)
- [Retrieval and reranking metrics](aggregated/retrieval_metrics.json)
- [Routing metrics](aggregated/routing_metrics.json)
- [Latency metrics](aggregated/latency_metrics.json)
- [Comparison CSV](comparison.csv)
- [Human review workbook](manual_review.md)
- [Chart latency](charts/latency.png)
- [Chart mrr](charts/mrr.png)
- [Chart ndcg](charts/ndcg.png)
- [Chart recall](charts/recall.png)
- [Chart reranking_impact](charts/reranking_impact.png)
- [Chart routing_comparison](charts/routing_comparison.png)
- [Chart routing_confusion](charts/routing_confusion.png)

## Resume the same run

From the repository root, link the local model caches and resume. Completed cases are skipped. To prioritize the remaining answers, add `--stage generation`.

```bash
phase9_cache="$(mktemp -d /tmp/phase9-hf-XXXXXX)"
ln -s "$PWD/.cache/huggingface/hub/models--BAAI--bge-m3" "$phase9_cache/"
ln -s "$HOME/.cache/huggingface/hub/models--BAAI--bge-reranker-v2-m3" "$phase9_cache/"
export HF_HUB_CACHE="$phase9_cache" HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
export OMP_NUM_THREADS=8 MKL_NUM_THREADS=8 MPLCONFIGDIR=/tmp/phase9-mpl
.cache/cpu-validation/bin/python -m evaluation.run_benchmark --resume
```

The `report` stage rebuilds outputs without calling models. A new run uses a separate `--output` directory.
