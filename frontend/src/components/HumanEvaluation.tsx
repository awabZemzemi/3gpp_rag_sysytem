import { lazy, Suspense, useState } from 'react'
import type { ReactNode } from 'react'
import { ChevronDown, Search } from 'lucide-react'
import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import { evaluation, groups, percent, questions, scoreLabels, scoreTones } from '../data/evaluation'
import type { ReviewQuestion } from '../data/evaluation'

const RetrievedEvidence = lazy(async () => {
  const { default: rows } = await import('../data/evaluationRetrieved.json')
  return { default: ({ id }: { id: string }) => rows[id as keyof typeof rows].map(({ chunk_id, text }) =>
    <details key={chunk_id}><summary><code>{chunk_id}</code></summary><pre className="passage-text">{text}</pre></details>,
  ) }
})

const GenerationEvidence = lazy(async () => {
  const { default: rows } = await import('../data/evaluationContext.json')
  return { default: ({ id }: { id: string }) => rows[id as keyof typeof rows].map((source) =>
    <details key={source.source_id}>
      <summary>{source.source_id} · {source.specification_id} §{source.section_number} {source.section_title}</summary>
      <p className="eval-muted"><code>{source.chunk_id}</code></p><pre className="passage-text">{source.text}</pre>
    </details>,
  ) }
})

function EvidenceDisclosure({ title, children }: { title: string; children: ReactNode }) {
  const [open, setOpen] = useState(false)
  return <details className="eval-evidence" onToggle={(event) => setOpen(event.currentTarget.open)}>
    <summary>{title}</summary>
    {open && <Suspense fallback={<p className="eval-muted" role="status">Loading evidence…</p>}>{children}</Suspense>}
  </details>
}

function ReviewText({ text }: { text: string }) {
  return <div className="markdown eval-review-text">
    <ReactMarkdown remarkPlugins={[remarkGfm]}>{text.replace(/^ {4}/gm, '')}</ReactMarkdown>
  </div>
}

export function HumanSummary() {
  const { correctness, semantic_abstention: abstention } = evaluation.human
  const answerable = correctness.overall.maximum / 2
  const scores = [2, 1, 0] as const
  return <div className="eval-summary">
    <section className="eval-card" aria-labelledby="category-heading">
      <h2 id="category-heading">Correctness by category</h2>
      <div className="eval-category-chart">
        {groups.slice(0, 3).map(([key, letter, name]) => {
          const { points, maximum } = correctness[key as Exclude<typeof key, 'out_of_corpus'>]
          const ratio = points / maximum
          return <div className="eval-bar-row" key={key}>
            <div><span className="eval-id">{letter}</span> {name}</div>
            <strong>{points}/{maximum} <span>· {percent(ratio)}</span></strong>
            <div className="eval-track" aria-hidden="true"><span style={{ width: percent(ratio) }} /></div>
          </div>
        })}
      </div>
      <div className="eval-abstain-strip">
        <div><span className="eval-id">D</span> Outside corpus <small>Semantic abstention</small></div>
        <strong>{abstention.passed}/{abstention.total} <span>· {percent(abstention.passed / abstention.total)}</span></strong>
      </div>
    </section>
    <section className="eval-card" aria-labelledby="distribution-heading">
      <h2 id="distribution-heading">Answer outcomes</h2>
      <p className="eval-muted">{answerable} answerable questions</p>
      <div className="eval-distribution" aria-hidden="true">
        {scores.map((score) => <span key={score} className={scoreTones[score]}
          style={{ flex: correctness.score_counts[score] }} />)}
      </div>
      <ul className="eval-score-legend">
        {scores.map((score) => <li key={score}>
          <span className={`eval-dot ${scoreTones[score]}`} aria-hidden="true" />
          <span>{scoreLabels[score]}</span><strong>{correctness.score_counts[score]}</strong>
        </li>)}
      </ul>
    </section>
  </div>
}

function QuestionReview({ question }: { question: ReviewQuestion }) {
  const [open, setOpen] = useState(false)
  const { score, abstention, notes } = question
  return <details className="eval-question" onToggle={(event) => setOpen(event.currentTarget.open)}>
    <summary>
      <span className="eval-id">{question.id}</span>
      <span className="eval-question-title">{question.question}</span>
      <span className={`eval-pill ${score === null ? 'neutral' : scoreTones[score]}`}>
        {score === null ? `Abstention ${abstention === 'PASS' ? 'passed' : 'failed'}` : `${scoreLabels[score]} · ${score}/2`}
      </span>
      <ChevronDown className="eval-chevron" size={16} aria-hidden="true" />
    </summary>
    {open && <div className="eval-question-details">
      <div className="eval-answer-grid">
        <section><h4>Reference answer</h4><ReviewText text={question.reference} /></section>
        <section><h4>Generated answer</h4><ReviewText text={question.answer} /></section>
      </div>
      <dl className="eval-question-meta">
        <div><dt>Correctness</dt><dd>{score === null ? 'Outside the correctness rubric' : `${score}/2`}</dd></div>
        <div><dt>Identifier and metadata validation</dt><dd>{question.validation_passed ? 'Passed' : 'Failed'}</dd></div>
        {question.exact_refusal !== null && <div><dt>Exact refusal</dt><dd>{question.exact_refusal ? 'Matched' : 'Did not match'}</dd></div>}
        {question.fallback_reason && <div><dt>Saved fallback</dt><dd><code>{question.fallback_reason}</code></dd></div>}
      </dl>
      <section><h4>Correctness assessment</h4><ReviewText text={notes.correctness} /></section>
      <div className="eval-answer-grid">
        <section><h4>Faithfulness assessment</h4><ReviewText text={notes.faithfulness} />
          <ReviewText text={notes.fully_supported} /></section>
        <section><h4>Citation support assessment</h4><ReviewText text={notes.citations} /></section>
      </div>
      {abstention && <section><h4>Semantic abstention</h4><ReviewText text={notes.abstention} /></section>}
      <section><h4>Identified problems</h4><ReviewText text={notes.problems} /></section>
      <section><h4>Reviewer comments</h4><ReviewText text={notes.comments} /></section>
      <details className="eval-evidence"><summary>Expected citation sections</summary>
        <ReviewText text={question.expected_citations} />
      </details>
      {question.retrieved_count > 0 && <EvidenceDisclosure title={`Retrieved evidence (${question.retrieved_count})`}>
        <RetrievedEvidence id={question.id} />
      </EvidenceDisclosure>}
      {question.context_count > 0 && <EvidenceDisclosure title={`Evidence sent to the generator (${question.context_count})`}>
        <GenerationEvidence id={question.id} />
      </EvidenceDisclosure>}
    </div>}
  </details>
}

export function HumanReview() {
  const [search, setSearch] = useState('')
  const [category, setCategory] = useState('all')
  const [score, setScore] = useState('all')
  const [problem, setProblem] = useState('all')
  const query = search.trim().toLowerCase()
  const filtered = questions.filter((question) => (
    (category === 'all' || question.category === category)
    && (score === 'all' || String(question.score) === score)
    && (problem === 'all'
      || (problem === 'citation' && question.citation_problem)
      || (problem === 'faithfulness' && question.faithfulness_problem)
      || (problem === 'abstention' && question.abstention === 'FAIL'))
    && `${question.id} ${question.question}`.toLowerCase().includes(query)
  ))
  const reset = () => { setSearch(''); setCategory('all'); setScore('all'); setProblem('all') }

  return <section id="human-review" className="eval-section" aria-labelledby="human-review-heading">
    <div className="eval-section-heading">
      <div><h2 id="human-review-heading">Question-level human review</h2>
        <p>Explore answers, ratings, reviewer notes and source passages.</p></div>
      <span className="eval-pill neutral" role="status">{filtered.length} of {questions.length} questions</span>
    </div>
    <div className="eval-filters">
      <label className="eval-search">Search questions
        <span><Search size={16} aria-hidden="true" /><input type="search" value={search}
          placeholder="Question ID or text" onChange={(event) => setSearch(event.target.value)} /></span>
      </label>
      <label>Category<select value={category} onChange={(event) => setCategory(event.target.value)}>
        <option value="all">All categories</option>
        {groups.map(([key, letter, name]) => <option key={key} value={key}>{letter} — {name}</option>)}
      </select></label>
      <label>Correctness<select value={score} onChange={(event) => setScore(event.target.value)}>
        <option value="all">All outcomes</option>
        <option value="2">2 — Fully correct</option>
        <option value="1">1 — Partially correct</option>
        <option value="0">0 — Incorrect or unanswered</option>
        <option value="null">Outside corpus</option>
      </select></label>
      <label>Review issues<select value={problem} onChange={(event) => setProblem(event.target.value)}>
        <option value="all">Any review status</option>
        <option value="citation">Citation problems</option>
        <option value="faithfulness">Faithfulness problems</option>
        <option value="abstention">Abstention failures</option>
      </select></label>
    </div>
    {!filtered.length && <div className="eval-empty"><p>No questions match these filters.</p>
      <button type="button" className="utility-button" onClick={reset}>Clear filters</button>
    </div>}
    {groups.map(([key, letter, name]) => {
      const items = filtered.filter((question) => question.category === key)
      if (!items.length) return null
      return <div className="eval-question-group" key={key}>
        <h3><span className="eval-id">{letter}</span> {name} <span className="eval-muted">({items.length})</span></h3>
        {items.map((question) => <QuestionReview key={question.id} question={question} />)}
      </div>
    })}
  </section>
}
