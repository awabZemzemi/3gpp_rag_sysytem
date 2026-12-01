import data from './evaluation.json'

export const evaluation = data
export const groups = [
  ['ts_23_501', 'A', 'TS 23.501'],
  ['ts_24_501', 'B', 'TS 24.501'],
  ['transversal', 'C', 'Cross-specification'],
  ['out_of_corpus', 'D', 'Outside corpus'],
] as const

export const scoreLabels = { 2: 'Fully correct', 1: 'Partially correct', 0: 'Incorrect or unanswered' } as const
export const scoreTones = { 2: 'good', 1: 'partial', 0: 'poor' } as const
export const percent = (value: number) => new Intl.NumberFormat('en', {
  style: 'percent', maximumFractionDigits: 1,
}).format(value)

export type ReviewQuestion = (typeof data.questions)[number] & {
  score: keyof typeof scoreLabels | null
}
export const questions = data.questions as ReviewQuestion[]
