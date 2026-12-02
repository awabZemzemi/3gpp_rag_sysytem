import { lazy, Suspense, useEffect, useRef, useState } from 'react'
import { Activity, ChartNoAxesColumnIncreasing, Menu, MessageSquare, SlidersHorizontal } from 'lucide-react'
import { ChatInput } from './components/ChatInput'
import { ChatWindow } from './components/ChatWindow'
import { Dialog } from './components/Primitives'
import { RetrievalSettings } from './components/RetrievalSettings'
import { Sidebar } from './components/Sidebar'
import { SourceDetail } from './components/Sources'
import { answerFailure, ask, getHealth } from './services/api'
import { loadWorkspace, saveWorkspace } from './storage'
import { chatOptions, defaults, modeLabels, settingsError } from './types'
import type { CitationPassage, HealthResponse, Turn } from './types'

const EvaluationPage = lazy(() => import('./components/EvaluationPage'))
const onEvaluationPage = () => window.location.hash === '#evaluation'

function conversationTitle(question: string) {
  const text = question.replace(/\s+/g, ' ')
  return text.length > 62 ? text.slice(0, 61).trimEnd() + '…' : text
}

function healthLabel(health: HealthResponse | null | undefined) {
  if (health === undefined) return 'Checking services'
  if (!health) return 'Backend offline'
  if (health.qdrant !== 'ready' || health.groq !== 'configured' || health.bm25 !== 'ready') return 'Check services'
  return 'Services ready'
}

export default function App() {
  const [workspace, setWorkspace] = useState(loadWorkspace)
  const [storageWarning, setStorageWarning] = useState(false)
  const [source, setSource] = useState<CitationPassage | null>(null)
  const [settingsOpen, setSettingsOpen] = useState(false)
  const [healthOpen, setHealthOpen] = useState(false)
  const [clearOpen, setClearOpen] = useState(false)
  const [sidebarOpen, setSidebarOpen] = useState(false)
  const [evaluationOpen, setEvaluationOpen] = useState(onEvaluationPage)
  const [pendingId, setPendingId] = useState<string | null>(null)
  const running = useRef(false)
  const [health, setHealth] = useState<HealthResponse | null>()
  const active = workspace.conversations.find(({ id }) => id === workspace.activeId)
  const currentSettings = workspace.research ? workspace.settings : defaults
  const configError = settingsError(currentSettings)

  useEffect(() => {
    setStorageWarning(!saveWorkspace(workspace))
  }, [workspace])

  function refreshHealth() {
    setHealth(undefined)
    void getHealth().then(setHealth, () => setHealth(null))
  }

  useEffect(() => { refreshHealth() }, [])

  useEffect(() => {
    const syncPage = () => setEvaluationOpen(onEvaluationPage())
    window.addEventListener('hashchange', syncPage)
    return () => window.removeEventListener('hashchange', syncPage)
  }, [])

  useEffect(() => {
    if (!sidebarOpen) return
    const onKey = (event: KeyboardEvent) => {
      if (event.key === 'Escape') setSidebarOpen(false)
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [sidebarOpen])

  function select(id: string | null) {
    if (onEvaluationPage()) window.location.hash = ''
    setEvaluationOpen(false)
    setWorkspace((state) => ({ ...state, activeId: id }))
    setSidebarOpen(false)
    setSource(null)
  }

  function remove(id: string) {
    setWorkspace((state) => {
      const conversations = state.conversations.filter((conversation) => conversation.id !== id)
      return { ...state, conversations, activeId: state.activeId === id ? null : state.activeId }
    })
  }

  function updateTurn(conversationId: string, turn: Turn) {
    setWorkspace((state) => ({
      ...state,
      conversations: state.conversations.map((conversation) => conversation.id === conversationId ? {
        ...conversation, turns: conversation.turns.map((old) => old.id === turn.id ? turn : old),
      } : conversation),
    }))
  }

  async function submit(conversationId: string, turn: Turn) {
    running.current = true
    setPendingId(turn.id)
    try {
      const response = await ask(turn.question, turn.options)
      const error = response.fallback_used ? answerFailure(response.fallback_reason) : undefined
      updateTurn(conversationId, { ...turn, response, error })
    } catch (error) {
      updateTurn(conversationId, { ...turn, error: error instanceof Error ? error.message : 'The request failed. Try again.' })
    } finally {
      running.current = false
      setPendingId(null)
    }
  }

  function send(question: string) {
    if (!question.trim() || question.length > 2000 || running.current || configError) return false
    const turn = { id: crypto.randomUUID(), question, options: chatOptions(currentSettings) }
    const id = active?.id ?? crypto.randomUUID()
    setWorkspace((state) => {
      const conversations = active ? state.conversations.map((conversation) => conversation.id === id
        ? { ...conversation, turns: [...conversation.turns, turn] } : conversation) : [
        { id, title: conversationTitle(question), turns: [turn] }, ...state.conversations,
      ]
      return { ...state, activeId: id, conversations }
    })
    void submit(id, turn)
    return true
  }

  function retry(turn: Turn) {
    if (running.current || !active) return
    const next = { id: turn.id, question: turn.question, options: turn.options }
    updateTurn(active.id, next)
    void submit(active.id, next)
  }

  const status = healthLabel(health)
  return <div className="workspace">
    <Sidebar conversations={workspace.conversations} activeId={!evaluationOpen ? active?.id ?? null : null}
      evaluationOpen={evaluationOpen} open={sidebarOpen} research={workspace.research}
      onSelect={select} onDelete={remove} onNew={() => select(null)} onClear={() => setClearOpen(true)}
      onSettings={() => { setSidebarOpen(false); setSettingsOpen(true) }} onClose={() => setSidebarOpen(false)} />
    <main className="main-panel">
      <header className="topbar">
        <button className="icon-button mobile-only" type="button" aria-label="Open sidebar" aria-expanded={sidebarOpen}
          aria-controls="conversation-sidebar" onClick={() => setSidebarOpen(!sidebarOpen)}><Menu size={21} /></button>
        <div className="topbar-title">{evaluationOpen ? <ChartNoAxesColumnIncreasing size={16} aria-hidden="true" />
          : <MessageSquare size={16} aria-hidden="true" />}
          <span>{evaluationOpen ? 'Evaluation' : active?.title ?? 'New conversation'}</span></div>
        {!evaluationOpen && <button type="button" className="health-status" onClick={() => { refreshHealth(); setHealthOpen(true) }}>
          <span className={status === 'Services ready' ? 'status-dot ready' : `status-dot ${health === undefined ? 'checking' : 'attention'}`} />
          <span>{status}</span>
        </button>}
      </header>
      {evaluationOpen ? <Suspense fallback={<p className="workspace-warning" role="status">Loading evaluation…</p>}>
        <EvaluationPage />
      </Suspense> : <>
      {workspace.research && <button type="button" className="research-summary" onClick={() => setSettingsOpen(true)}>
        <SlidersHorizontal size={15} /> <strong>Research Mode</strong>
        <span>{modeLabels[currentSettings.mode]} · {currentSettings.scope === 'automatic' ? 'Automatic routing'
          : currentSettings.scope === 'both' ? 'Both specifications' : currentSettings.scope} · Top {currentSettings.topK || '—'}{currentSettings.rerank
          ? ` · Rerank ${currentSettings.candidateK || '—'}` : ' · Reranking off'}</span>
      </button>}
      {storageWarning && <p className="workspace-warning" role="status">Browser storage is unavailable or full. New changes may be lost when this page closes.</p>}
      <ChatWindow key={active?.id ?? 'empty'} turns={active?.turns ?? []} pendingId={pendingId}
        busy={!!pendingId || !!configError} onQuestion={send} onRetry={retry} onSource={setSource} />
      <ChatInput busy={!!pendingId} error={configError} onSend={send} />
      </>}
    </main>
    {settingsOpen && <RetrievalSettings research={workspace.research} settings={workspace.settings}
      onToggle={(research) => setWorkspace((state) => ({ ...state, research }))}
      onChange={(settings) => setWorkspace((state) => ({ ...state, settings }))}
      onClose={() => setSettingsOpen(false)} />}
    {source && <SourceDetail source={source} onClose={() => setSource(null)} />}
    {clearOpen && <Dialog title="Clear conversation history?" onClose={() => setClearOpen(false)}>
      <p className="dialog-description">This removes all conversations saved in this browser.</p>
      <div className="dialog-actions">
        <button type="button" className="utility-button" onClick={() => setClearOpen(false)}>Cancel</button>
        <button type="button" className="danger-button" onClick={() => {
          setWorkspace((state) => ({ ...state, activeId: null, conversations: [] }))
          setClearOpen(false)
          setSidebarOpen(false)
        }}>Clear history</button>
      </div>
    </Dialog>}
    {healthOpen && <Dialog title="Local services" onClose={() => setHealthOpen(false)}>
      <dl className="health-details">
        <div><dt><Activity size={16} /> Backend</dt><dd>{health ? 'Available' : health === undefined ? 'Checking…' : 'Unreachable'}</dd></div>
        {health && <>
          <div><dt>Qdrant</dt><dd>{health.qdrant === 'ready' ? 'Ready' : health.qdrant === 'collection_missing' ? 'Collection missing' : 'Unavailable'}</dd></div>
          <div><dt>Groq</dt><dd>{health.groq === 'configured' ? 'Key configured' : 'Key missing or model misconfigured'}</dd></div>
          <div><dt>BM25</dt><dd>{health.bm25 === 'ready' ? 'Processed chunks available' : 'Processed chunks missing'}</dd></div>
        </>}
      </dl>
    </Dialog>}
  </div>
}
