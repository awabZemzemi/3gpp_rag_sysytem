import { lazy, Suspense, useState } from 'react'
import { evaluation, percent, questions } from '../data/evaluation'

const modes = ['dense', 'bm25', 'hybrid'] as const
const labels = { dense: 'Dense', bm25: 'BM25', hybrid: 'Hybrid (RRF)' }
const metrics = [
  ['candidate_recall@20', 'Candidate Recall@20'], ['recall@3', 'Recall@3'], ['recall@5', 'Recall@5'],
  ['recall@10', 'Recall@10'], ['mrr@5', 'MRR@5'], ['mrr@10', 'MRR@10'], ['ndcg@5', 'nDCG@5'],
  ['ndcg@10', 'nDCG@10'], ['precision@5', 'Precision@5'], ['precision@10', 'Precision@10'],
] as const
const scores = evaluation.retrieval.configurations
const routeLabels = { TS_23_501: 'TS 23.501', TS_24_501: 'TS 24.501', BOTH: 'Both' }
const routes = ['TS_23_501', 'TS_24_501', 'BOTH'] as const
const routeLabel = (route: string) => routeLabels[route as keyof typeof routeLabels] ?? route
const fmt = (value: number | null, digits = 4) => value === null ? '—' : value.toFixed(digits)
const delta = (value: number) => `${value > 0 ? '+' : ''}${fmt(value)}`
const duration = (ms: number | null) => ms === null ? '—' : ms < 1000 ? `${ms.toFixed(1)} ms` : `${(ms / 1000).toFixed(2)} s`

export function RetrievalBenchmark() {
  return <section className="eval-section" id="retrieval" aria-labelledby="retrieval-heading">
    <div className="eval-section-heading"><div><h2 id="retrieval-heading">Retrieval</h2>
      <p>Baseline runs with the expected specification scope. Highest values per metric are highlighted.</p></div>
      <span className="eval-pill neutral">Automated</span>
    </div>
    <div className="eval-card">
      <h3>Section nDCG@5</h3>
      <div className="eval-category-chart">{modes.map((mode) => {
        const value = scores[mode].overall['ndcg@5']
        return <div className="eval-bar-row" key={mode}>
          <div>{labels[mode]}</div><strong>{fmt(value)}</strong>
          <div className="eval-track" aria-hidden="true"><span style={{ width: percent(value) }} /></div>
        </div>
      })}</div>
      <div className="eval-table-scroll"><table className="eval-table">
        <caption>Section-level baseline metrics</caption>
        <thead><tr><th scope="col">Metric</th>{modes.map((mode) => <th scope="col" key={mode}>{labels[mode]}</th>)}</tr></thead>
        <tbody><tr><th scope="row">Questions</th>{modes.map((mode) => <td key={mode}>{scores[mode].overall.count}</td>)}</tr>
          {metrics.map(([key, label]) => {
            const best = Math.max(...modes.map((mode) => scores[mode].overall[key]))
            return <tr key={key}><th scope="row">{label}</th>{modes.map((mode) => {
              const value = scores[mode].overall[key]
              return <td key={mode} className={value === best ? 'eval-best' : undefined}>{fmt(value)}
                {value === best && <span className="sr-only"> (highest)</span>}</td>
            })}</tr>
          })}
        </tbody>
      </table></div>
    </div>
  </section>
}

const RerankingMovements = lazy(async () => {
  const { default: movements } = await import('../data/evaluationMovements.json')
  return { default: function CandidateMovements() {
    const [mode, setMode] = useState<(typeof modes)[number]>('hybrid')
    const [question, setQuestion] = useState(questions[0].id)
    const comparisons = movements[mode]
    const comparison = comparisons[question as keyof typeof comparisons]
    return <>
        <div className="eval-filters eval-filters-small">
          <label>Reranking mode<select value={mode} onChange={(event) => setMode(event.target.value as typeof mode)}>
            {modes.map((key) => <option key={key} value={key}>{labels[key]}</option>)}
          </select></label>
          <label>Reranking question<select value={question} onChange={(event) => setQuestion(event.target.value)}>
            {questions.filter((row) => row.score !== null).map((row) => <option key={row.id}>{row.id}</option>)}
          </select></label>
        </div>
        <p className="eval-muted">{questions.find((row) => row.id === question)?.question}</p>
        {comparison ? <div className="eval-table-scroll"><table className="eval-table">
          <caption>{question} candidate ranks and scores</caption>
          <thead><tr><th scope="col">Source section</th><th scope="col">Initial rank</th><th scope="col">Reranked rank</th>
            <th scope="col">Retrieval score</th><th scope="col">Reranker score</th></tr></thead>
          <tbody>{comparison.map((row) => <tr key={row.chunk_id}>
            <th scope="row">{row.section[0]} §{row.section[2]} {row.section[3]}<small><code>{row.chunk_id}</code></small></th>
            <td>{row.old_rank}</td><td>{row.new_rank ?? '—'}</td><td>{fmt(row.retrieval_score)}</td>
            <td>{fmt(row.reranker_score)}</td></tr>)}</tbody>
        </table></div> : <p className="eval-muted">No saved candidate movements for this question.</p>}
    </>
  } }
})

export function RerankingBenchmark() {
  const reranking = evaluation.retrieval.reranking
  const [showMovements, setShowMovements] = useState(false)
  const selected = metrics.filter(([key]) => ['recall@5', 'mrr@5', 'ndcg@5'].includes(key))
  return <section className="eval-section" id="reranking" aria-labelledby="reranking-heading">
    <div className="eval-section-heading"><div><h2 id="reranking-heading">Cross-encoder reranking</h2>
      <p>Matched cases from the frozen candidate pools. Reranker scores were produced on Kaggle.</p></div>
      <span className="eval-pill neutral">Automated</span>
    </div>
    <div className="eval-card">
      <div className="eval-table-scroll"><table className="eval-table">
        <caption>Metrics before and after reranking</caption>
        <thead><tr><th scope="col">Mode</th><th scope="col">Matched cases</th>{selected.map(([key,label]) =>
          <th scope="col" key={key}>{label} gain</th>)}<th scope="col">Improved / unchanged / reduced nDCG@5</th></tr></thead>
        <tbody>{modes.map((key) => {
          const before = scores[key].overall
          const after = scores[`${key}_reranked`].overall
          const result = reranking[key]
          return <tr key={key}><th scope="row">{labels[key]}</th><td>{result.count}</td>
            {selected.map(([metric]) => <td key={metric} className="eval-comparison">
              <span>{fmt(before[metric])} → {fmt(after[metric])}</span>
              <small className={after[metric] < before[metric] ? 'eval-loss' : 'eval-best'}>
                {delta(after[metric] - before[metric])}</small>
            </td>)}<td>{result.outcomes.improved} / {result.outcomes.unchanged} / {result.outcomes.reduced}</td></tr>
        })}</tbody>
      </table></div>
      <details className="eval-evidence" onToggle={(event) => setShowMovements(event.currentTarget.open)}>
        <summary>Inspect candidate ranks and scores</summary>
        {showMovements && <Suspense fallback={<p className="eval-muted" role="status">Loading candidate ranks…</p>}>
          <RerankingMovements />
        </Suspense>}
      </details>
    </div>
  </section>
}

export function RoutingBenchmark() {
  const [wrongOnly, setWrongOnly] = useState(true)
  const { classification, retrieval_comparison: byScope } = evaluation.routing
  const cases = evaluation.routing_cases.filter((row) => !wrongOnly || row.expected !== row.predicted)
  return <section className="eval-section" id="routing" aria-labelledby="routing-heading">
    <div className="eval-section-heading"><div><h2 id="routing-heading">Specification routing</h2>
      <p>{classification.count} predictions · {percent(classification.accuracy)} accuracy · Macro F1 {fmt(classification.macro_f1)} · {classification.fallback_count} fallbacks</p></div>
      <span className="eval-pill neutral">Automated</span>
    </div>
    <div className="eval-card">
      <div className="eval-table-scroll"><table className="eval-table eval-matrix">
        <caption>Confusion matrix and per-route recall</caption>
        <thead><tr><th scope="col">Expected ↓ / Predicted →</th>{routes.map((route) => <th scope="col" key={route}>{routeLabel(route)}</th>)}
          <th scope="col">Recall</th></tr></thead>
        <tbody>{routes.map((expected) => <tr key={expected}><th scope="row">{routeLabel(expected)}</th>
          {routes.map((predicted) => {
            const count = classification.confusion_matrix[expected][predicted]
            return <td key={predicted} className={count && expected !== predicted ? 'eval-loss' : expected === predicted ? 'eval-matrix-match' : undefined}>
              {count}</td>
          })}<td>{percent(classification.per_class[expected].recall)}</td>
        </tr>)}</tbody>
      </table></div>
      <div className="eval-table-scroll"><table className="eval-table">
        <caption>Hybrid retrieval and reranking by routing scope</caption>
        <thead><tr><th scope="col">Scope</th><th scope="col">Matched cases</th><th scope="col">Recall@5</th><th scope="col">Recall@10</th><th scope="col">MRR@5</th></tr></thead>
        <tbody>{([['no_routing', 'Both specifications'], ['oracle', 'Expected (oracle)'], ['automatic', 'Predicted (automatic)']] as const).map(([key, label]) => {
          const row = byScope[key]
          return <tr key={key}><th scope="row">{label}</th><td>{row.count}</td>
            <td>{fmt(row['recall@5'])}</td><td>{fmt(row['recall@10'])}</td><td>{fmt(row['mrr@5'])}</td></tr>
        })}</tbody>
      </table></div>
      <details className="eval-evidence">
        <summary>Inspect routing decisions</summary>
        <label className="eval-check"><input type="checkbox" checked={wrongOnly} onChange={(event) => setWrongOnly(event.target.checked)} />
          Show only incorrect routes</label>
        <div className="eval-table-scroll"><table className="eval-table">
          <caption>Saved routing decisions ({cases.length})</caption>
          <thead><tr><th scope="col">Question ID</th><th scope="col">Expected</th><th scope="col">Predicted</th><th scope="col">Rationale</th></tr></thead>
          <tbody>{cases.map((row) => <tr key={row.id}><th scope="row">{row.id}</th><td>{routeLabel(row.expected)}</td>
            <td className={row.expected !== row.predicted ? 'eval-loss' : undefined}>{routeLabel(row.predicted)}</td>
            <td>{row.rationale}</td></tr>)}</tbody>
        </table></div>
      </details>
    </div>
  </section>
}

export function PerformanceBenchmark() {
  const { latency, cpu, reranker, configuration } = evaluation
  const rows = [
    ['Dense retrieval (end-to-end)', latency.dense.total_ms],
    ['BM25 retrieval (end-to-end)', latency.bm25.total_ms],
    ['Hybrid retrieval (end-to-end)', latency.hybrid.total_ms],
    ['Groq specification routing', latency.routing.routing_ms],
    ['Query embedding during generation', latency.generation.embedding_ms],
    ['Qdrant search during generation', latency.generation.dense_ms],
    ['BM25 search during generation', latency.generation.bm25_ms],
    ['Cross-encoder during generation', latency.generation.rerank_ms],
    ['Cross-encoder (cold starts)', latency.warmth['generation.rerank.cold']],
    ['Cross-encoder (warm)', latency.warmth['generation.rerank.warm']],
    ['Groq answer generation', latency.generation.generation_ms],
    ['End-to-end generation', latency.generation.total_ms],
  ] as const
  const batch = latency.kaggle_reranking_batch
  return <section className="eval-section" id="performance" aria-labelledby="performance-heading">
    <div className="eval-section-heading"><div><h2 id="performance-heading">Performance and latency</h2>
      <p>Local CPU timings and a separate Kaggle GPU batch.</p></div><span className="eval-pill neutral">Measured</span>
    </div>
    <div className="eval-card">
      <h3>Median local time during answer generation</h3>
      <div className="eval-category-chart">
        {([['Cross-encoder', latency.generation.rerank_ms], ['Embedding', latency.generation.embedding_ms],
           ['Groq generation', latency.generation.generation_ms]] as const).map(([label, row]) =>
          <div className="eval-bar-row" key={label}><div>{label}</div><strong>{duration(row.median)}</strong>
            <div className="eval-track" aria-hidden="true"><span style={{ width: percent(row.median / latency.generation.total_ms.median) }} /></div>
          </div>)}
      </div>
      <div className="eval-table-scroll"><table className="eval-table">
        <caption>Local experiment timings</caption>
        <thead><tr><th scope="col">Stage</th><th scope="col">Samples</th><th scope="col">Median</th><th scope="col">Mean</th><th scope="col">P95</th></tr></thead>
        <tbody>{rows.map(([label, row]) => <tr key={label}><th scope="row">{label}</th>
          <td>{row.count}</td><td>{duration(row.median)}</td><td>{duration(row.mean)}</td><td>{duration(row.p95)}</td>
        </tr>)}</tbody>
      </table></div>
      <p className="eval-muted">P95 is omitted when fewer than five samples were recorded.</p>
      <details className="eval-evidence">
        <summary>Devices, model versions and GPU batch</summary>
        <dl className="eval-question-meta">
          <div><dt>Local CPU</dt><dd>{cpu.processor} · {cpu.torch_threads} PyTorch threads</dd></div>
          <div><dt>Kaggle GPU</dt><dd>{batch.gpu} · CUDA {batch.cuda} · {reranker.dtype}</dd></div>
          <div><dt>Kaggle cross-encoder batch</dt><dd>{batch.unique_pairs.toLocaleString('en')} pairs · {batch.scoring_seconds.toFixed(2)} s scoring · {batch.model_load_seconds.toFixed(2)} s setup</dd></div>
          <div><dt>Embedding checkpoint</dt><dd><code>{configuration.embedding}</code></dd></div>
          <div><dt>Cross-encoder checkpoint</dt><dd><code>{reranker.model_name}@{reranker.revision}</code></dd></div>
          <div><dt>Groq model</dt><dd><code>{configuration.groq_model}</code></dd></div>
          <div><dt>Cross-encoder configuration</dt><dd>{reranker.max_length} tokens · batch size {reranker.batch_size}</dd></div>
          <div><dt>Retrieval configuration</dt><dd>{configuration.candidate_k} candidates · top {configuration.retrieval_top_k} · RRF k={configuration.rrf_constant}</dd></div>
        </dl>
        <p className="eval-muted">GPU timings describe one deduplicated scoring batch. Local timings are measured per saved question or stage.</p>
      </details>
    </div>
  </section>
}

export function AutomatedFindings() {
  const top = modes.reduce((best, mode) => scores[`${mode}_reranked`].overall['ndcg@5']
    > scores[`${best}_reranked`].overall['ndcg@5'] ? mode : best)
  const best = scores[`${top}_reranked`].overall
  const wrongBoth = evaluation.routing_cases.filter((row) => row.expected === 'BOTH' && row.predicted !== 'BOTH').length
  return <ul className="eval-findings-list">
    <li>{labels[top]} with reranking had the highest section nDCG@5 ({fmt(best['ndcg@5'])}) among the six retrieval configurations.</li>
    <li>{wrongBoth} of {evaluation.routing.classification.per_class.BOTH.support} cross-specification questions were routed to a single specification.</li>
    <li>CPU cross-encoder scoring was the largest median generation stage at {duration(evaluation.latency.generation.rerank_ms.median)}.</li>
    <li>The frozen benchmark includes ten answerable questions per group and three outside-corpus cases. Human ratings describe the saved answers in this snapshot.</li>
  </ul>
}
