import { useEffect, useRef } from 'react'
import type { CitationPassage, Turn } from '../types'
import { ChatMessage } from './ChatMessage'
import { WelcomeScreen } from './WelcomeScreen'

export function ChatWindow({ turns, pendingId, busy, onQuestion, onRetry, onSource }: {
  turns: Turn[]
  pendingId: string | null
  busy: boolean
  onQuestion: (question: string) => void
  onRetry: (turn: Turn) => void
  onSource: (source: CitationPassage) => void
}) {
  const scroll = useRef<HTMLDivElement>(null)
  const follow = useRef(true)
  const last = turns.at(-1)

  useEffect(() => {
    if (follow.current && scroll.current) scroll.current.scrollTop = scroll.current.scrollHeight
  }, [last])

  return <div ref={scroll} className={turns.length ? 'chat-scroll' : 'chat-scroll empty-chat'} onScroll={(event) => {
    const element = event.currentTarget
    follow.current = element.scrollHeight - element.scrollTop - element.clientHeight < 140
  }}>
    {turns.length === 0 ? <WelcomeScreen onQuestion={onQuestion} busy={busy} /> :
      <div className="chat-content" role="log" aria-label="Messages">
        {turns.map((turn) => <ChatMessage key={turn.id} turn={turn} pending={turn.id === pendingId}
          busy={busy} onRetry={() => onRetry(turn)} onSource={onSource} />)}
      </div>}
  </div>
}
