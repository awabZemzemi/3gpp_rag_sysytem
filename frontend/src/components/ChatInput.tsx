import { useId, useState } from 'react'
import { Info, Send } from 'lucide-react'

export function ChatInput({ busy, error, onSend }: {
  busy: boolean
  error: string | null
  onSend: (question: string) => boolean
}) {
  const [draft, setDraft] = useState('')
  const inputId = useId()
  const hintId = useId()
  const disabled = busy || !!error || !draft.trim()

  function submit() {
    if (!disabled && onSend(draft)) setDraft('')
  }

  return <div className="composer-area">
    {error && <div className="composer-error" role="alert"><Info size={16} />{error}</div>}
    <form className="composer" onSubmit={(event) => { event.preventDefault(); submit() }}>
      <label className="sr-only" htmlFor={inputId}>Ask a 5G question</label>
      <textarea id={inputId} aria-describedby={hintId} placeholder="Ask a question about 5G…" rows={1} maxLength={2000} value={draft}
        onChange={(event) => setDraft(event.target.value)} onKeyDown={(event) => {
          if (event.key === 'Enter' && !event.shiftKey && !event.nativeEvent.isComposing) {
            event.preventDefault()
            submit()
          }
        }} />
      <button type="submit" className="send-button" aria-label="Send question" title="Send question" disabled={disabled}>
        <Send size={18} strokeWidth={2} />
      </button>
    </form>
    <div className="composer-caption" id={hintId}><span>Ask your question in English or French. Answers are generated in English.</span><span className="composer-shortcut"><kbd>Enter</kbd> to send</span></div>
  </div>
}
