import { defaults } from './types'
import type { Conversation, Settings } from './types'

const key = '5g-spec-assistant.v1'

export interface Workspace {
  conversations: Conversation[]
  activeId: string | null
  research: boolean
  settings: Settings
}

export function loadWorkspace(): Workspace {
  const empty: Workspace = { conversations: [], activeId: null, research: false, settings: defaults }
  try {
    const saved = JSON.parse(localStorage.getItem(key) || 'null') as Workspace | null
    if (!saved || !Array.isArray(saved.conversations)) return empty
    return {
      ...empty,
      ...saved,
      conversations: saved.conversations.map((conversation) => ({
        ...conversation,
        turns: conversation.turns.map((turn) => turn.response || turn.error
          ? turn : { ...turn, error: 'This request was interrupted. Retry to run it again.' }),
      })),
      settings: { ...defaults, ...saved.settings },
    }
  } catch {
    return empty
  }
}

export function saveWorkspace(workspace: Workspace): boolean {
  try {
    localStorage.setItem(key, JSON.stringify(workspace))
    return true
  } catch {
    return false
  }
}
