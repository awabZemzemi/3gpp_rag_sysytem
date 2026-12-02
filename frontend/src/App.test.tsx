import { act, render, screen, waitFor, within } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import App from './App'
import type { ChatResponse } from './types'

const passage = {
  source_id: 'S1',
  specification_id: 'TS 24.501',
  release: 18,
  version: '18.14.0',
  section_number: '10.2',
  section_title: 'Timers of 5GS mobility management',
  chunk_id: 'ts24-t3510-id',
  text: 'Table 10.2.1\nT3510 | 15 s | Transmission of REGISTRATION REQUEST',
}

const answer: ChatResponse = {
  question: 'What is T3510?',
  answer: '### Timer behavior\n\n- It starts after transmission [S1].\n\n| Timer | Seconds |\n| --- | --- |\n| T3510 | 15 |\n\nUnknown citation [S99]\n\n```text\nT3510\n```',
  selected_route: 'TS_24_501',
  specification_filter: 'TS 24.501',
  routing: { route: 'TS_24_501', rationale: 'This is a NAS timer.', source: 'groq',
    fallback_used: false, fallback_reason: null },
  retrieval_mode: 'hybrid',
  rerank: true,
  results: [{ ...passage, score: 0.0325, dense_score: 0.7, dense_rank: 1, bm25_score: 3.55,
    bm25_rank: 2, retrieval_rank: 1, reranker_score: 4.2, rerank_rank: 1 }],
  citations: [passage],
  insufficient_evidence: false,
  fallback_used: false,
  fallback_reason: null,
}

const post = vi.fn<(body: Record<string, unknown>) => Promise<Response>>()

function json(value: unknown, status = 200) {
  return new Response(JSON.stringify(value), { status })
}

beforeEach(() => {
  localStorage.clear()
  post.mockReset().mockImplementation(async () => json(answer))
  vi.stubGlobal('fetch', vi.fn(async (url: string, init?: RequestInit) => url.endsWith('/api/health')
    ? json({ backend: 'available', qdrant: 'ready', groq: 'configured', bm25: 'ready' })
    : post(JSON.parse(String(init?.body)))))
})

afterEach(() => vi.unstubAllGlobals())

async function submit(user: ReturnType<typeof userEvent.setup>, question: string) {
  await user.type(screen.getByRole('textbox', { name: 'Ask a 5G question' }), question)
  await user.click(screen.getByRole('button', { name: 'Send question' }))
}

describe('5G Spec Assistant', () => {
  it('shows language guidance and sends the original French question', async () => {
    const user = userEvent.setup()
    const question = ' Quel est le rôle de l’AMF ? '
    render(<App />)
    expect(screen.getByRole('textbox', { name: 'Ask a 5G question' })).toHaveAccessibleDescription(
      /Ask your question in English or French\. Answers are generated in English\./,
    )
    await submit(user, question)
    await waitFor(() => expect(post).toHaveBeenCalledWith(expect.objectContaining({ question })))
  })

  it('uses normal defaults and hides advanced controls until enabled', async () => {
    const user = userEvent.setup()
    render(<App />)
    expect(screen.getByRole('heading', { name: '5G Spec Assistant' })).toBeInTheDocument()
    expect(screen.getByRole('button', { name: 'Send question' })).toBeDisabled()
    await user.click(screen.getByRole('button', { name: 'Settings' }))
    const dialog = screen.getByRole('dialog', { name: 'Settings' })
    expect(within(dialog).getByRole('switch', { name: /Research Mode/ })).not.toBeChecked()
    expect(within(dialog).queryByRole('combobox')).not.toBeInTheDocument()
    await user.click(within(dialog).getByRole('button', { name: 'Close dialog' }))
    await user.click(screen.getByRole('button', { name: 'What is the purpose of timer T3510?' }))
    await screen.findByText('Timer behavior')
    expect(post).toHaveBeenCalledExactlyOnceWith({
      question: 'What is the purpose of timer T3510?', retrieval_mode: 'hybrid',
      automatic_routing: true, specification: null, rerank: true, candidate_k: 20, top_k: 5,
    })
    expect(screen.queryByRole('heading', { name: 'Try a question' })).not.toBeInTheDocument()
  })

  it('renders markdown and resolves only known citations to the exact passage', async () => {
    const user = userEvent.setup()
    render(<App />)
    await submit(user, 'What is T3510?')
    expect(await screen.findByRole('heading', { name: 'Timer behavior' })).toBeVisible()
    expect(screen.getByRole('listitem')).toHaveTextContent('It starts after transmission')
    expect(screen.getByRole('table', { name: '' })).toHaveTextContent('15')
    expect(screen.getByText('[S99]')).toBeVisible()
    expect(screen.queryByRole('button', { name: /View source S99/ })).not.toBeInTheDocument()
    await user.click(screen.getByRole('button', { name: 'View source S1, TS 24.501' }))
    const details = screen.getByRole('dialog', { name: 'Source S1' })
    expect(details).toHaveTextContent('TS 24.501')
    expect(details).toHaveTextContent('18.14.0')
    expect(details).toHaveTextContent('10.2')
    expect(details).toHaveTextContent('ts24-t3510-id')
    expect(details).toHaveTextContent('Transmission of REGISTRATION REQUEST')
    await user.click(within(details).getByRole('button', { name: 'Copy source reference' }))
    expect(await navigator.clipboard.readText()).toContain('chunk ts24-t3510-id')
    await user.click(within(details).getByRole('button', { name: 'Close dialog' }))
    await user.click(screen.getByText('Sources', { exact: true }))
    await user.click(screen.getByRole('button', { name: /Timers of 5GS mobility management/ }))
    expect(screen.getByRole('dialog', { name: 'Source S1' })).toBeVisible()
    await user.click(screen.getByRole('button', { name: 'Close dialog' }))
    await user.click(screen.getByText('How this answer was generated'))
    expect(screen.getByText('This is a NAS timer.')).toBeVisible()
    expect(screen.getByText('4.2000')).toBeVisible()
    await user.click(screen.getByRole('button', { name: 'Copy answer' }))
    expect(await navigator.clipboard.readText()).toBe(answer.answer)
  })

  it('propagates research settings across conversations, validates and resets them', async () => {
    const user = userEvent.setup()
    render(<App />)
    await user.click(screen.getByRole('button', { name: 'Settings' }))
    const settings = within(screen.getByRole('dialog', { name: 'Settings' }))
    await user.click(settings.getByRole('switch', { name: /Research Mode/ }))
    await user.selectOptions(settings.getByRole('combobox', { name: 'Retrieval mode' }), 'bm25')
    await user.selectOptions(settings.getByRole('combobox', { name: /Specification scope/ }), 'TS 24.501')
    const count = settings.getByRole('spinbutton', { name: 'Candidate count' })
    await user.clear(count)
    await user.type(count, '2')
    expect(settings.getByRole('alert')).toHaveTextContent('Candidate count must be at least final top-k')
    await user.clear(count)
    await user.type(count, '30')
    const top = settings.getByRole('spinbutton', { name: 'Final top-k' })
    await user.clear(top)
    await user.type(top, '3')
    await user.click(settings.getByRole('button', { name: 'Close dialog' }))
    expect(screen.getByRole('button', { name: /Research Mode.*BM25 keyword search.*TS 24.501/ })).toBeVisible()
    await submit(user, 'Compare timer behavior')
    await screen.findByText('Timer behavior')
    expect(post).toHaveBeenLastCalledWith({
      question: 'Compare timer behavior', retrieval_mode: 'bm25', automatic_routing: false,
      specification: 'TS 24.501', rerank: true, candidate_k: 30, top_k: 3,
    })
    await user.click(screen.getByRole('button', { name: 'New conversation' }))
    expect(screen.getByRole('button', { name: /Research Mode.*BM25/ })).toBeVisible()
    await user.click(screen.getByRole('button', { name: /Settings/ }))
    const changed = within(screen.getByRole('dialog', { name: 'Settings' }))
    await user.click(changed.getByRole('button', { name: 'Reset to defaults' }))
    expect(changed.getByRole('combobox', { name: 'Retrieval mode' })).toHaveValue('hybrid')
    expect(changed.getByRole('spinbutton', { name: 'Candidate count' })).toHaveValue(20)
    await user.click(changed.getByRole('switch', { name: /Research Mode/ }))
    expect(changed.queryByRole('combobox')).not.toBeInTheDocument()
  })

  it('preserves separate conversations on reload and supports deleting and clearing them', async () => {
    const user = userEvent.setup()
    const app = render(<App />)
    const history = () => within(screen.getByRole('navigation', { name: 'Conversation history' }))
    await submit(user, 'First question')
    await screen.findByText('Timer behavior')
    await user.click(screen.getByRole('button', { name: 'New conversation' }))
    await submit(user, 'Second question')
    await screen.findByText('Timer behavior')
    await user.click(history().getByRole('button', { name: 'First question' }))
    const messages = () => within(screen.getByLabelText('Messages'))
    expect(messages().getByText('First question')).toBeVisible()
    expect(messages().queryByText('Second question')).not.toBeInTheDocument()
    app.unmount()
    render(<App />)
    expect(messages().getByText('First question')).toBeVisible()
    await user.click(history().getByRole('button', { name: 'Delete First question' }))
    expect(history().queryByRole('button', { name: 'First question' })).not.toBeInTheDocument()
    await user.click(history().getByRole('button', { name: 'Clear conversation history' }))
    await user.click(within(screen.getByRole('dialog')).getByRole('button', { name: 'Clear history' }))
    expect(history().queryByRole('button', { name: 'Second question' })).not.toBeInTheDocument()
  })

  it('blocks duplicates while loading and retries the original question after an HTTP error', async () => {
    let finish!: (response: Response) => void
    post.mockImplementationOnce(() => new Promise((resolve) => { finish = resolve }))
    const user = userEvent.setup()
    render(<App />)
    await submit(user, 'Timer problem')
    expect(screen.getByText('Searching the specifications…')).toBeVisible()
    await user.type(screen.getByRole('textbox', { name: 'Ask a 5G question' }), 'Another attempt{enter}')
    expect(post).toHaveBeenCalledTimes(1)
    expect(screen.getByRole('button', { name: 'Send question' })).toBeDisabled()
    await act(async () => finish(json({ code: 'qdrant_unavailable', message: 'Qdrant is unavailable.' }, 503)))
    expect(screen.getByRole('alert')).toHaveTextContent('Qdrant is unavailable.')
    expect(within(screen.getByLabelText('Messages')).getByText('Timer problem')).toBeVisible()
    await user.click(screen.getByRole('button', { name: 'Retry question' }))
    await screen.findByText('Timer behavior')
    expect(post).toHaveBeenCalledTimes(2)
    expect(post.mock.calls[1][0]).toEqual(post.mock.calls[0][0])
  })

  it('provides useful guidance for Groq rate limits and a disconnected backend', async () => {
    post.mockResolvedValueOnce(json({ ...answer, fallback_used: true, fallback_reason: 'rate_limited' }))
      .mockRejectedValueOnce(new Error('private network detail'))
    const user = userEvent.setup()
    render(<App />)
    await submit(user, 'AMF routing')
    expect(await screen.findByRole('alert')).toHaveTextContent('Groq is rate limited')
    await user.click(screen.getByRole('button', { name: 'Retry question' }))
    await waitFor(() => expect(screen.getByRole('alert')).toHaveTextContent('The backend is unreachable'))
    expect(screen.queryByText('private network detail')).not.toBeInTheDocument()
  })

  it('retries a citation failure on the same turn and displays the verified citations', async () => {
    post.mockResolvedValueOnce(json({ ...answer, fallback_used: true, fallback_reason: 'invalid_citations', citations: [] }))
    const user = userEvent.setup()
    render(<App />)
    await submit(user, 'How does T3510 stop?')
    expect(await screen.findByRole('alert')).toHaveTextContent('A cited answer could not be verified')
    await user.click(screen.getByRole('button', { name: 'Retry question' }))
    expect(await screen.findByRole('button', { name: 'View source S1, TS 24.501' })).toBeVisible()
    expect(screen.queryByRole('alert')).not.toBeInTheDocument()
    expect(post.mock.calls[1][0]).toEqual(post.mock.calls[0][0])
    expect(within(screen.getByLabelText('Messages')).getAllByText('How does T3510 stop?')).toHaveLength(1)
  })
})
