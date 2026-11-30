import type { ChatOptions, ChatResponse, HealthResponse } from '../types'

const base = (import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000').replace(/\/+$/, '')

async function request<T>(path: string, timeout: number, body?: object): Promise<T> {
  const signal = AbortSignal.timeout(timeout)
  let response: Response
  try {
    response = await fetch(base + path, {
      signal,
      ...(body ? {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body),
      } : {}),
    })
  } catch {
    throw new Error(signal.aborted
      ? 'The request timed out. The first search can take longer while models load.'
      : 'The backend is unreachable. Check that the local API is running.')
  }
  const result = await response.json().catch(() => null)
  if (!response.ok || !result) {
    throw new Error(typeof result?.message === 'string'
      ? result.message : 'The backend returned an unexpected response.')
  }
  return result
}

export function getHealth() {
  return request<HealthResponse>('/api/health', 5_000)
}

export function ask(question: string, options: ChatOptions) {
  return request<ChatResponse>('/api/chat', 120_000, { question, ...options })
}

export function answerFailure(reason: string | null): string {
  switch (reason) {
    case 'rate_limited': return 'Groq is rate limited. Wait a moment, then retry.'
    case 'timeout': return 'Groq timed out. Try the question again.'
    case 'connection_error': return 'The backend could not reach Groq. Check the connection and retry.'
    case 'authentication_error': return 'Groq declined the backend credentials. Check the server configuration.'
    case 'model_unavailable': return 'The Groq model is temporarily unavailable.'
    case 'invalid_citations':
    case 'uncited_answer': return 'The draft could not be verified against its citations. Try again.'
    default: return 'A grounded answer is temporarily unavailable. Try again.'
  }
}
