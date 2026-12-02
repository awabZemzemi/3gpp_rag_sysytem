import { fireEvent, render, screen, within } from '@testing-library/react'
import { afterEach, describe, expect, it, vi } from 'vitest'
import App from '../App'
import EvaluationPage from './EvaluationPage'

afterEach(() => {
  window.history.replaceState(null, '', '/')
  vi.unstubAllGlobals()
})

describe('Evaluation dashboard', () => {
  it('opens from the existing sidebar and returns to chat', async () => {
    vi.stubGlobal('fetch', vi.fn(async () => Response.json({ qdrant: 'ready', groq: 'configured', bm25: 'ready' })))
    render(<App />)
    fireEvent.click(screen.getByRole('link', { name: 'Evaluation' }))
    expect(await screen.findByRole('heading', { name: 'Evaluation', level: 1 })).toBeVisible()
    expect(screen.getByRole('link', { name: 'Evaluation' })).toHaveAttribute('aria-current', 'page')
    expect(screen.queryByRole('textbox', { name: 'Ask a 5G question' })).toBeNull()
    fireEvent.click(screen.getByRole('button', { name: 'New conversation' }))
    expect(screen.getByRole('textbox', { name: 'Ask a 5G question' })).toBeVisible()
  })

  it('shows all 33 unique cases and keeps correctness separate from abstention', () => {
    render(<EvaluationPage />)
    const region = within(screen.getByRole('region', { name: 'Question-level human review' }))
    const ids = region.getAllByText(/^[A-D]\d{2}$/).map((element) => element.textContent)
    expect(ids).toHaveLength(33)
    expect(new Set(ids).size).toBe(33)
    expect(region.getByRole('status')).toHaveTextContent('33 of 33 questions')
    const categories = within(screen.getByRole('region', { name: 'Correctness by category' }))
    expect(categories.getByText('75%', { exact: false })).toBeVisible()
    expect(categories.getByText('80%', { exact: false })).toBeVisible()
    expect(categories.getByText('35%', { exact: false })).toBeVisible()
    expect(screen.getByText('63.3%')).toBeVisible()
    expect(screen.getByText('3/3 exact refusals.', { exact: false })).toBeVisible()
    expect(screen.getByRole('link', { name: 'Download human review' }))
      .toHaveAttribute('download', 'human_review_benchmark_v1.0_completed.txt')
  })

  it('combines filters and search, opens a review, and loads its source passages', async () => {
    render(<EvaluationPage />)
    const region = within(screen.getByRole('region', { name: 'Question-level human review' }))
    fireEvent.change(region.getByLabelText('Category'), { target: { value: 'transversal' } })
    expect(region.getByRole('status')).toHaveTextContent('10 of 33 questions')
    fireEvent.change(region.getByLabelText('Correctness'), { target: { value: '1' } })
    expect(region.getByRole('status')).toHaveTextContent('7 of 33 questions')
    fireEvent.change(region.getByLabelText('Review issues'), { target: { value: 'citation' } })
    expect(region.queryByText('C07')).toBeNull()
    fireEvent.change(region.getByLabelText('Search questions'), { target: { value: 'c02' } })
    expect(region.getByRole('status')).toHaveTextContent('1 of 33 questions')
    const details = region.getByText('C02').closest('summary')!
    fireEvent.click(details)
    expect(await region.findByRole('heading', { name: 'Reference answer' })).toBeVisible()
    expect(region.getByRole('heading', { name: 'Generated answer' })).toBeVisible()
    expect(region.getByRole('heading', { name: 'Citation support assessment' })).toBeVisible()
    expect(region.getByRole('heading', { name: 'Identified problems' })).toBeVisible()
    expect(region.getByText('Identifier and metadata validation')).toBeVisible()
    const evidence = region.getByText(/^Retrieved evidence \(/)
    fireEvent.click(evidence)
    const chunks = await within(evidence.closest('details')!).findAllByText(/^ts-24\.501-r18-v18\.14\.0-/, {
      selector: 'summary > code',
    })
    expect(chunks[0]).toBeVisible()
    fireEvent.change(region.getByLabelText('Review issues'), { target: { value: 'faithfulness' } })
    expect(region.getByRole('status')).toHaveTextContent('1 of 33 questions')
    fireEvent.change(region.getByLabelText('Review issues'), { target: { value: 'abstention' } })
    expect(region.getByText('No questions match these filters.')).toBeVisible()
    fireEvent.click(region.getByRole('button', { name: 'Clear filters' }))
    fireEvent.change(region.getByLabelText('Search questions'), { target: { value: 'Docker image digest' } })
    expect(region.getByRole('status')).toHaveTextContent('1 of 33 questions')
    expect(region.getByText('D02')).toBeVisible()
  })

  it('switches reranking pools and shows saved routing decisions', async () => {
    render(<EvaluationPage />)
    fireEvent.click(screen.getByText('Inspect candidate ranks and scores'))
    const question = await screen.findByLabelText('Reranking question', {}, { timeout: 4_000 })
    fireEvent.change(question, { target: { value: 'C05' } })
    fireEvent.change(screen.getByLabelText('Reranking mode'), { target: { value: 'dense' } })
    const ranks = screen.getByRole('table', { name: 'C05 candidate ranks and scores' })
    expect(within(ranks).getAllByRole('row')).toHaveLength(21)
    fireEvent.click(screen.getByText('Inspect routing decisions'))
    expect(screen.getByRole('table', { name: 'Saved routing decisions (6)' })).toBeVisible()
    fireEvent.click(screen.getByLabelText('Show only incorrect routes'))
    expect(screen.getByRole('table', { name: 'Saved routing decisions (30)' })).toBeVisible()
  })
})
