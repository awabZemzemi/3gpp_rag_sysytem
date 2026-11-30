import { useEffect, useId, useRef, useState } from 'react'
import type { ReactNode } from 'react'
import { Check, Copy, RadioTower, X } from 'lucide-react'

export function Brand({ large = false }: { large?: boolean }) {
  return <span className={large ? 'brand brand-large' : 'brand'} aria-hidden="true">
    <RadioTower size={large ? 37 : 19} strokeWidth={1.6} />
  </span>
}

export function CopyButton({ text, label }: { text: string; label: string }) {
  const [status, setStatus] = useState('')
  useEffect(() => {
    if (!status) return
    const timer = window.setTimeout(() => setStatus(''), 2000)
    return () => window.clearTimeout(timer)
  }, [status])
  return <button className="utility-button" type="button" aria-label={label} onClick={async () => {
    try {
      await navigator.clipboard.writeText(text)
      setStatus('Copied')
    } catch {
      setStatus('Copy failed')
    }
  }}>
    {status === 'Copied' ? <Check size={15} /> : <Copy size={15} />} <span aria-live="polite">{status || label}</span>
  </button>
}

export function Dialog({ title, children, onClose }: {
  title: string
  children: ReactNode
  onClose: () => void
}) {
  const ref = useRef<HTMLDialogElement>(null)
  const titleId = useId()
  useEffect(() => {
    const dialog = ref.current
    const invoker = document.activeElement
    if (dialog && !dialog.open) dialog.showModal()
    return () => {
      if (dialog?.open) dialog.close()
      if (invoker instanceof HTMLElement && invoker.isConnected) invoker.focus()
    }
  }, [])
  return <dialog ref={ref} className="dialog" aria-labelledby={titleId}
    onCancel={(event) => { event.preventDefault(); onClose() }}
    onClick={(event) => { if (event.target === event.currentTarget) onClose() }}>
    <div className="dialog-body">
      <header className="dialog-header">
        <h2 id={titleId}>{title}</h2>
        <button className="icon-button" type="button" aria-label="Close dialog" onClick={onClose}><X size={20} /></button>
      </header>
      {children}
    </div>
  </dialog>
}
