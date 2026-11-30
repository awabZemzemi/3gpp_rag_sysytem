import { BookOpen, ChevronDown, FileText } from 'lucide-react'
import type { CitationPassage } from '../types'
import { CopyButton, Dialog } from './Primitives'

function reference(source: CitationPassage) {
  const section = source.section_number ? `§${source.section_number} ` : ''
  return `${source.specification_id}, Release ${source.release}, V${source.version}, ${section}${source.section_title} (chunk ${source.chunk_id})`
}

export function SpecTag({ specification }: { specification: string }) {
  return <span className={specification === 'TS 24.501' ? 'spec-tag spec-nas' : 'spec-tag'}>{specification}</span>
}

export function Citation({ source, onOpen }: { source: CitationPassage; onOpen: (source: CitationPassage) => void }) {
  return <button className="citation" type="button" onClick={() => onOpen(source)}
    title={reference(source)} aria-label={`View source ${source.source_id}, ${source.specification_id}`}>
    {source.source_id}
  </button>
}

export function Sources({ sources, onOpen }: { sources: CitationPassage[]; onOpen: (source: CitationPassage) => void }) {
  if (!sources.length) return null
  return <details className="response-details">
    <summary><BookOpen size={16} /> Sources <span className="details-count">{sources.length}</span><ChevronDown className="details-chevron" size={15} /></summary>
    <div className="sources-list">
      {sources.map((source) => <button type="button" className="source-card" key={source.source_id} onClick={() => onOpen(source)}>
        <FileText size={17} /><span><strong>{source.section_number && `§${source.section_number} · `}{source.section_title}</strong>
          <small><SpecTag specification={source.specification_id} /> {source.source_id}</small></span>
      </button>)}
    </div>
  </details>
}

export function SourceDetail({ source, onClose }: { source: CitationPassage; onClose: () => void }) {
  return <Dialog title={`Source ${source.source_id}`} onClose={onClose}>
    <div className="source-heading">
      <SpecTag specification={source.specification_id} />
      <h3>{source.section_title}</h3>
    </div>
    <dl className="source-metadata">
      <div><dt>Release</dt><dd>{source.release}</dd></div>
      <div><dt>Version</dt><dd>{source.version}</dd></div>
      {source.section_number && <div><dt>Section</dt><dd>{source.section_number}</dd></div>}
      <div className="chunk-id"><dt>Chunk ID</dt><dd><code>{source.chunk_id}</code></dd></div>
    </dl>
    <div className="passage-heading"><h4>Original passage</h4>
      <CopyButton text={reference(source)} label="Copy source reference" /></div>
    <pre className="passage-text">{source.text}</pre>
  </Dialog>
}
