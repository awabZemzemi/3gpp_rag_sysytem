import { CircleAlert, LoaderCircle, RotateCcw } from 'lucide-react'
import type { Parent, Root, Text } from 'mdast'
import Markdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import { visit } from 'unist-util-visit'
import type { CitationPassage, Turn } from '../types'
import { Brand, CopyButton } from './Primitives'
import { Citation, Sources } from './Sources'
import { RetrievalDetails } from './RetrievalDetails'

function citationsAsButtons() {
  return (tree: Root) => {
    visit(tree, 'text', (node, index, parent) => {
      if (index === undefined || !parent || parent.type === 'link' || parent.type === 'linkReference') return
      const replacements: Text[] = []
      let offset = 0
      for (const match of node.value.matchAll(/\[(S[1-9][0-9]*)\]/g)) {
        if (match.index > offset)
          replacements.push({ type: 'text', value: node.value.slice(offset, match.index) })
        replacements.push({
          type: 'text',
          value: match[0],
          data: { hName: 'span', hProperties: { 'data-source-id': match[1] },
            hChildren: [{ type: 'text', value: match[0] }] },
        } as Text)
        offset = match.index + match[0].length
      }
      if (!offset) return
      if (offset < node.value.length) replacements.push({ type: 'text', value: node.value.slice(offset) })
      const children = (parent as Parent).children
      children.splice(index, 1, ...replacements)
      return index + replacements.length
    })
  }
}

export function ChatMessage({ turn, pending, busy, onRetry, onSource }: {
  turn: Turn
  pending: boolean
  busy: boolean
  onRetry: () => void
  onSource: (source: CitationPassage) => void
}) {
  const response = turn.response
  const references = new Map(response?.citations.map((source) => [source.source_id, source]))
  return <article className="turn">
    <div className="user-message">{turn.question}</div>
    <div className="assistant-message">
      <div className="assistant-heading"><Brand /><h2>5G Spec Assistant</h2></div>
      {pending && <div className="loading" role="status"><LoaderCircle size={18} /><span>Searching the specifications…</span></div>}
      {turn.error && <div className="chat-error">
        <p role="alert"><CircleAlert size={17} />{turn.error}</p>
        <button type="button" className="utility-button" disabled={busy} onClick={onRetry}><RotateCcw size={15} /> Retry question</button>
      </div>}
      {response && <>
        {!turn.error && <>
          <div className="markdown">
            <Markdown skipHtml remarkPlugins={[remarkGfm, citationsAsButtons]} components={{
              a: ({ children }) => <span>{children}</span>,
              img: ({ alt }) => alt ? <span>{alt}</span> : null,
              span: ({ node, children }) => {
                const id = node?.properties['data-source-id']
                const source = typeof id === 'string' ? references.get(id) : undefined
                return source ? <Citation source={source} onOpen={onSource} /> : <span>{children}</span>
              },
              table: ({ children }) => <div className="markdown-table"><table>{children}</table></div>,
            }}>{response.answer}</Markdown>
          </div>
          {response.insufficient_evidence && <p className="insufficient"><CircleAlert size={15} /> Limited evidence</p>}
          <CopyButton text={response.answer} label="Copy answer" />
          <Sources sources={response.citations} onOpen={onSource} />
        </>}
        <RetrievalDetails response={response} />
      </>}
    </div>
  </article>
}
