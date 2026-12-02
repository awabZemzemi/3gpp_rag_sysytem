import { ArrowDownToLine, ChartNoAxesColumnIncreasing, CircleCheck, ListChecks, ShieldCheck } from 'lucide-react'
import ReactMarkdown from 'react-markdown'
import report from '../../../evaluation/results-kaggle/evaluation_report_draft.md?url'
import review from '../../../evaluation/results-kaggle/human_review_completed.txt?url'
import comparison from '../../../evaluation/results-kaggle/comparison.csv?url'
import humanMetrics from '../../../evaluation/results-kaggle/aggregated/human_review_metrics.json?url'
import retrievalMetrics from '../../../evaluation/results-kaggle/aggregated/retrieval_metrics.json?url'
import routingMetrics from '../../../evaluation/results-kaggle/aggregated/routing_metrics.json?url'
import latencyMetrics from '../../../evaluation/results-kaggle/aggregated/latency_metrics.json?url'
import manifest from '../../../evaluation/results-kaggle/run.json?url'
import { evaluation, percent, questions } from '../data/evaluation'
import {
  AutomatedFindings, PerformanceBenchmark, RerankingBenchmark, RetrievalBenchmark, RoutingBenchmark,
} from './AutomatedBenchmarks'
import { HumanReview, HumanSummary } from './HumanEvaluation'
import './evaluation.css'

const sections = [
  ['overview', 'Overview'], ['human-review', 'Human review'], ['generation', 'Generation'],
  ['retrieval', 'Retrieval'], ['reranking', 'Reranking'], ['routing', 'Routing'],
  ['performance', 'Performance'], ['findings', 'Findings'],
] as const

function BenchmarkOverview() {
  const { correctness, reviewed_questions: reviewed, semantic_abstention: abstention } = evaluation.human
  const answerable = correctness.overall.maximum / 2
  const cards = [
    { label: 'Reviewed questions', value: reviewed, detail: `${answerable} answerable · ${abstention.total} outside corpus`, icon: ListChecks },
    { label: 'Overall correctness', value: percent(correctness.overall.points / correctness.overall.maximum), detail: `${correctness.overall.points} / ${correctness.overall.maximum} possible points`, icon: ChartNoAxesColumnIncreasing },
    { label: 'Fully correct', value: correctness.score_counts[2], detail: `of ${answerable} answerable questions`, icon: CircleCheck },
    { label: 'Semantic abstention', value: `${abstention.passed}/${abstention.total}`, detail: 'Outside-corpus questions passed', icon: ShieldCheck },
  ]
  const retrieval = Object.values(evaluation.retrieval.configurations)
  const completed = retrieval.filter(({ overall }) => overall.count === answerable).length

  return <section id="overview" className="eval-section">
    <div className="eval-kpis">
      {cards.map(({ detail, icon: Icon, label, value }) => <div className="eval-kpi" key={label}>
        <div><span>{label}</span><Icon size={17} aria-hidden="true" /></div>
        <strong>{value}</strong><p>{detail}</p>
      </div>)}
    </div>
    <HumanSummary />
    <dl className="eval-progress">
      <div><dt>Retrieval configurations</dt><dd>{completed}/{retrieval.length} complete</dd></div>
      <div><dt>Routing predictions</dt><dd>{evaluation.routing.classification.count}/{answerable} complete</dd></div>
      <div><dt>Routing impact comparisons</dt><dd>{evaluation.routing.retrieval_comparison.oracle.count}/{answerable} complete</dd></div>
      <div><dt>Generated answers</dt><dd>{evaluation.generation_count}/{reviewed} complete</dd></div>
    </dl>
  </section>
}

function GenerationBenchmark() {
  const outside = questions.filter((row) => row.category === 'out_of_corpus')
  return <section className="eval-section" id="generation" aria-labelledby="generation-heading">
    <div className="eval-section-heading"><div><h2 id="generation-heading">Generation and abstention</h2>
      <p>{evaluation.generation_count} saved answers. Reference answers, generated answers, and evidence are available in the question-level review.</p></div>
    </div>
    <div className="eval-card">
      <h3>Outside-corpus cases</h3>
      <p className="eval-muted">{evaluation.exact_refusals}/{outside.length} exact refusals. These cases are excluded from correctness scoring.</p>
      <div className="eval-table-scroll"><table className="eval-table eval-outside">
        <caption>Abstention review</caption>
        <thead><tr><th scope="col">Question</th><th scope="col">Expected and generated refusal</th><th scope="col">Human review</th></tr></thead>
        <tbody>{outside.map((row) => <tr key={row.id}>
          <th scope="row"><code>{row.id}</code> {row.question}</th>
          <td>{row.reference === row.answer ? row.answer : <><div>Expected: {row.reference}</div><div>Generated: {row.answer}</div></>}</td>
          <td><strong>{row.abstention === 'PASS' ? 'Passed' : 'Failed'}</strong>
            <small>{row.flagged_unsupported ? 'Unsupported content flagged' : 'No unsupported claims or fabricated citations'}</small></td>
        </tr>)}</tbody>
      </table></div>
    </div>
  </section>
}

const downloads = [
  ['Completed human review', review, 'human_review_benchmark_v1.0_completed.txt'],
  ['Evaluation report', report, 'evaluation_report.md'],
  ['Comparison CSV', comparison, 'comparison.csv'],
  ['Human review scores', humanMetrics, 'human_review_metrics.json'],
  ['Retrieval and reranking metrics', retrievalMetrics, 'retrieval_metrics.json'],
  ['Routing metrics', routingMetrics, 'routing_metrics.json'],
  ['Latency metrics', latencyMetrics, 'latency_metrics.json'],
  ['Run manifest', manifest, 'run.json'],
] as const

export default function EvaluationPage() {
  return <div className="eval-scroll">
    <div className="eval-page">
      <header className="eval-intro">
        <div>
          <span className="eval-intro-meta">Frozen benchmark v{evaluation.version}</span>
          <h1>Evaluation</h1>
          <p>Human review and measured results for the 3GPP Release 18 assistant.</p>
        </div>
        <a className="eval-download" href={review} download={downloads[0][2]}>
          <ArrowDownToLine size={17} aria-hidden="true" /> Download human review
        </a>
      </header>
      <nav className="eval-nav" aria-label="Evaluation sections">
        {sections.map(([id, label]) => <button type="button" key={id}
          onClick={() => document.getElementById(id)?.scrollIntoView?.({ block: 'start' })}>{label}</button>)}
      </nav>
      <BenchmarkOverview />
      <HumanReview />
      <GenerationBenchmark />
      <RetrievalBenchmark />
      <RerankingBenchmark />
      <RoutingBenchmark />
      <PerformanceBenchmark />
      <section className="eval-section" id="findings" aria-labelledby="findings-heading">
        <div className="eval-section-heading"><div><h2 id="findings-heading">Findings and limitations</h2></div></div>
        <div className="eval-card eval-findings">
          <h3>From the human review</h3>
          <div className="markdown"><ReactMarkdown>{evaluation.review_findings}</ReactMarkdown></div>
          <h3>From the automated experiments</h3>
          <AutomatedFindings />
        </div>
        <details className="eval-card eval-artifacts">
          <summary>Benchmark artifacts</summary>
          <p className="eval-muted">Source snapshot <code>{evaluation.source_directory}</code></p>
          <ul>{downloads.map(([label, url, filename]) => <li key={filename}>
            <a className="utility-button" href={url} download={filename}><ArrowDownToLine size={15} aria-hidden="true" /> {label}</a>
          </li>)}</ul>
        </details>
      </section>
    </div>
  </div>
}
