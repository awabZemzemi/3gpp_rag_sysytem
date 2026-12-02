import { BookOpen, ChartNoAxesColumnIncreasing, MessageSquare, Plus, Settings, Trash2, X } from 'lucide-react'
import { Brand } from './Primitives'
import type { Conversation } from '../types'

interface Props {
  conversations: Conversation[]
  activeId: string | null
  evaluationOpen: boolean
  open: boolean
  research: boolean
  onSelect: (id: string) => void
  onDelete: (id: string) => void
  onNew: () => void
  onClear: () => void
  onSettings: () => void
  onClose: () => void
}

export function Sidebar(props: Props) {
  return <>
    {props.open && <button type="button" className="sidebar-backdrop" aria-label="Close navigation" onClick={props.onClose} />}
    <aside id="conversation-sidebar" className={props.open ? 'sidebar sidebar-open' : 'sidebar'} aria-label="Workspace">
      <div className="sidebar-brand">
        <Brand />
        <div><strong>5G Spec Assistant</strong><span>3GPP RESEARCH WORKSPACE</span></div>
        <button type="button" className="icon-button mobile-only ml-auto" aria-label="Close sidebar" onClick={props.onClose}><X size={20} /></button>
      </div>
      <button type="button" className="new-chat" onClick={props.onNew}><Plus size={18} /> New conversation</button>
      <a className="settings-entry evaluation-entry" href="#evaluation"
        aria-current={props.evaluationOpen ? 'page' : undefined} onClick={props.onClose}>
        <ChartNoAxesColumnIncreasing size={18} /> Evaluation
      </a>
      <nav className="history" aria-label="Conversation history">
        <div className="history-heading">
          <h2>Conversations</h2>
          {props.conversations.length > 0 && <button type="button" className="icon-button small-icon" title="Clear history"
            aria-label="Clear conversation history" onClick={props.onClear}><Trash2 size={15} /></button>}
        </div>
        {props.conversations.length === 0 && <p className="history-empty">No conversations yet.</p>}
        {props.conversations.map((conversation) => <div key={conversation.id} className={conversation.id === props.activeId ? 'history-row selected' : 'history-row'}>
          <button type="button" className="history-chat" aria-current={conversation.id === props.activeId ? 'page' : undefined}
            title={conversation.title} onClick={() => props.onSelect(conversation.id)}>
            <MessageSquare size={15} /><span>{conversation.title}</span>
          </button>
          <button type="button" className="icon-button delete-chat" aria-label={`Delete ${conversation.title}`}
            title="Delete conversation" onClick={() => props.onDelete(conversation.id)}><Trash2 size={15} /></button>
        </div>)}
      </nav>
      <footer className="sidebar-footer">
        <button type="button" className="settings-entry" onClick={props.onSettings}>
          <Settings size={18} /> Settings {props.research && <span className="research-indicator">On</span>}
        </button>
        <div className="sidebar-corpus"><BookOpen size={16} /><span>3GPP Release 18</span></div>
      </footer>
    </aside>
  </>
}
