import { ChevronDown, Workflow } from 'lucide-react'
import { modeLabels, routeLabels } from '../types'
import type { ChatResponse } from '../types'
import { SpecTag } from './Sources'

export function RetrievalDetails({ response }: { response: ChatResponse }) {
  const { routing, results } = response
  const seen = new Set<string>()
  const sections = results.filter((hit) => {
    const key = JSON.stringify([hit.specification_id, hit.section_number, hit.section_title])
    if (seen.has(key)) return false
    seen.add(key)
    return true
  })
  return <details className="response-details">
    <summary><Workflow size={16} /> How this answer was generated <ChevronDown className="details-chevron" size={15} /></summary>
    <div className="retrieval-details">
      <dl>
        <div><dt>Specification route</dt><dd>{routeLabels[response.selected_route]}</dd></div>
        <div><dt>Retrieval</dt><dd>{modeLabels[response.retrieval_mode]}</dd></div>
        <div><dt>Reranking</dt><dd>{response.rerank ? 'Enabled' : 'Off'}</dd></div>
        <div><dt>Retrieved chunks</dt><dd>{results.length}</dd></div>
        <div><dt>Routing fallback</dt><dd>{routing?.fallback_used ? 'Used' : routing?.source === 'groq' ? 'No' : 'Routing bypassed'}</dd></div>
      </dl>
      {routing?.rationale && <p>{routing.rationale}</p>}
      {sections.length > 0 && <p className="retrieved-sections"><strong>Retrieved sections</strong>{sections.map((source) =>
        <span key={source.chunk_id}><SpecTag specification={source.specification_id} /> {source.section_number ? `§${source.section_number}` : source.section_title}</span>)}
      </p>}
      {results.length > 0 && <div className="scores-wrap">
        <table className="scores-table">
          <caption>Scores by result order</caption>
          <thead><tr><th>#</th><th>Section</th><th>Retrieval</th><th>Dense</th><th>BM25</th><th>Reranker</th></tr></thead>
          <tbody>{results.map((hit, index) => <tr key={hit.chunk_id}>
            <td>{index + 1}</td><td>{hit.specification_id} {hit.section_number && `§${hit.section_number}`}</td>
            <td>{hit.score.toFixed(4)}</td><td>{hit.dense_score?.toFixed(4) ?? '—'}</td>
            <td>{hit.bm25_score?.toFixed(4) ?? '—'}</td><td>{hit.reranker_score?.toFixed(4) ?? '—'}</td>
          </tr>)}</tbody>
        </table>
      </div>}
    </div>
  </details>
}
