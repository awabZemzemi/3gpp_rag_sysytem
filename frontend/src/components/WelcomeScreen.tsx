import { Cable, Clock3, Layers3, Network, Radio } from 'lucide-react'
import { Brand } from './Primitives'

const examples = [
  { text: 'What are the responsibilities of the AMF?', icon: Network },
  { text: 'Explain the 5G registration procedure.', icon: Radio },
  { text: 'What is the purpose of timer T3510?', icon: Clock3 },
  { text: 'Explain the relationship between AMF and NAS signaling.', icon: Cable },
  { text: 'What is the difference between 5GMM and 5GSM?', icon: Layers3 },
]

export function WelcomeScreen({ onQuestion, busy }: { onQuestion: (question: string) => void; busy: boolean }) {
  return <section className="welcome" aria-labelledby="welcome-title">
    <Brand large />
    <h1 id="welcome-title">5G Spec Assistant</h1>
    <p className="welcome-description">Explore 5G architecture and NAS signaling with answers grounded in official 3GPP specifications.</p>
    <div className="welcome-specs" aria-label="Specifications in the corpus">
      <span className="spec-tag">TS 23.501 <span>Architecture</span></span>
      <span className="spec-tag spec-nas">TS 24.501 <span>NAS protocol</span></span>
    </div>
    <section className="suggestions" aria-labelledby="examples-title">
      <h2 id="examples-title">Try a question</h2>
      <div className="suggestion-grid">
        {examples.map(({ text, icon: Icon }) => <button type="button" className="suggestion" key={text}
          disabled={busy} onClick={() => onQuestion(text)}>
          <span className="suggestion-icon"><Icon size={17} strokeWidth={1.7} /></span>
          <span>{text}</span>
        </button>)}
      </div>
    </section>
  </section>
}
