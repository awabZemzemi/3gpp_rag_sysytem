export type RetrievalMode = 'dense' | 'bm25' | 'hybrid'
export type Specification = 'TS 23.501' | 'TS 24.501'
export type Scope = 'automatic' | 'both' | Specification
export type Route = 'TS_23_501' | 'TS_24_501' | 'BOTH'

export interface Settings {
  mode: RetrievalMode
  scope: Scope
  rerank: boolean
  candidateK: number
  topK: number
}

export const defaults: Settings = {
  mode: 'hybrid',
  scope: 'automatic',
  rerank: true,
  candidateK: 20,
  topK: 5,
}

export interface ChatOptions {
  retrieval_mode: RetrievalMode
  automatic_routing: boolean
  specification: Specification | null
  rerank: boolean
  candidate_k: number
  top_k: number
}

export function chatOptions(settings: Settings): ChatOptions {
  return {
    retrieval_mode: settings.mode,
    automatic_routing: settings.scope === 'automatic',
    specification: settings.scope === 'automatic' || settings.scope === 'both' ? null : settings.scope,
    rerank: settings.rerank,
    candidate_k: settings.rerank ? settings.candidateK : defaults.candidateK,
    top_k: settings.topK,
  }
}

export function settingsError(settings: Settings): string | null {
  if (!Number.isInteger(settings.topK) || settings.topK < 1 || settings.topK > 20)
    return 'Final top-k must be between 1 and 20.'
  if (settings.rerank && (
    !Number.isInteger(settings.candidateK) || settings.candidateK < settings.topK || settings.candidateK > 50
  ))
    return 'Candidate count must be at least final top-k and at most 50.'
  return null
}

export const modeLabels: Record<RetrievalMode, string> = {
  dense: 'Dense semantic search',
  bm25: 'BM25 keyword search',
  hybrid: 'Hybrid retrieval',
}

export const routeLabels: Record<Route, string> = {
  TS_23_501: 'TS 23.501',
  TS_24_501: 'TS 24.501',
  BOTH: 'Both specifications',
}

export interface Passage {
  specification_id: string
  release: number
  version: string
  section_number: string | null
  section_title: string
  chunk_id: string
  text: string
}

export interface CitationPassage extends Passage {
  source_id: string
}

export interface RankedChunk extends Passage {
  score: number
  dense_score: number | null
  dense_rank: number | null
  bm25_score: number | null
  bm25_rank: number | null
  retrieval_rank: number | null
  reranker_score: number | null
  rerank_rank: number | null
}

export interface ChatResponse {
  question: string
  selected_route: Route
  specification_filter: Specification | null
  routing: {
    route: Route
    rationale: string
    source: 'groq' | 'manual'
    fallback_used: boolean
    fallback_reason: string | null
  } | null
  retrieval_mode: RetrievalMode
  rerank: boolean
  results: RankedChunk[]
  answer: string
  citations: CitationPassage[]
  insufficient_evidence: boolean
  fallback_used: boolean
  fallback_reason: string | null
}

export interface Turn {
  id: string
  question: string
  options: ChatOptions
  response?: ChatResponse
  error?: string
}

export interface Conversation {
  id: string
  title: string
  turns: Turn[]
}

export interface HealthResponse {
  backend: 'available'
  qdrant: 'ready' | 'collection_missing' | 'unavailable'
  groq: 'configured' | 'unconfigured'
  bm25: 'ready' | 'chunks_missing'
}
