import { ChevronDown, RotateCcw } from 'lucide-react'
import { Dialog } from './Primitives'
import { defaults, modeLabels, settingsError } from '../types'
import type { RetrievalMode, Scope, Settings } from '../types'

interface Props {
  research: boolean
  settings: Settings
  onToggle: (enabled: boolean) => void
  onChange: (settings: Settings) => void
  onClose: () => void
}

export function RetrievalSettings({ research, settings, onToggle, onChange, onClose }: Props) {
  const error = settingsError(settings)
  return <Dialog title="Settings" onClose={onClose}>
    <label className="setting-row">
      <span><strong>Research Mode</strong><small>Choose the retrieval settings for new questions.</small></span>
      <input className="switch" type="checkbox" role="switch" checked={research} onChange={(event) => onToggle(event.target.checked)} />
    </label>
    {research && <div className="advanced-settings">
      <label>Retrieval mode
        <span className="select-wrap">
          <select value={settings.mode} onChange={(event) => onChange({ ...settings, mode: event.target.value as RetrievalMode })}>
            {Object.entries(modeLabels).map(([value, label]) => <option value={value} key={value}>{label}</option>)}
          </select><ChevronDown size={16} aria-hidden="true" />
        </span>
      </label>
      <label>Specification scope
        <span className="select-wrap">
          <select value={settings.scope} onChange={(event) => onChange({ ...settings, scope: event.target.value as Scope })}>
            <option value="automatic">Automatic routing (Groq)</option>
            <option value="TS 23.501">TS 23.501 · Architecture</option>
            <option value="TS 24.501">TS 24.501 · NAS protocol</option>
            <option value="both">Both specifications</option>
          </select><ChevronDown size={16} aria-hidden="true" />
        </span>
        <small>{settings.scope === 'automatic' ? 'Groq selects the specification scope for each question.'
          : 'This manual scope bypasses Groq routing.'}</small>
      </label>
      <label className="setting-row">
        <span><strong>Cross-encoder reranking</strong><small>Rescore candidates before building the answer.</small></span>
        <input className="switch" type="checkbox" role="switch" checked={settings.rerank}
          onChange={(event) => onChange({ ...settings, rerank: event.target.checked })} />
      </label>
      <div className="number-settings">
        <label>Candidate count
          <input type="number" min={1} max={50} value={settings.candidateK || ''}
            disabled={!settings.rerank} onChange={(event) => onChange({ ...settings, candidateK: Number(event.target.value) })} />
        </label>
        <label>Final top-k
          <input type="number" min={1} max={20} value={settings.topK || ''}
            onChange={(event) => onChange({ ...settings, topK: Number(event.target.value) })} />
        </label>
      </div>
      {error && <p className="field-error" role="alert">{error}</p>}
      <button type="button" className="utility-button" onClick={() => onChange(defaults)}><RotateCcw size={15} /> Reset to defaults</button>
    </div>}
  </Dialog>
}
