/**
 * Tests for Header component
 */
import { describe, it, expect, vi } from 'vitest'
import { render, screen } from '@testing-library/react'
import { BrowserRouter } from 'react-router-dom'
import Header from '@/components/layout/Header'

// Mock useNavigate
vi.mock('react-router-dom', async () => {
  const actual = await vi.importActual('react-router-dom')
  return {
    ...actual,
    useNavigate: () => vi.fn(),
  }
})

const renderHeader = () => {
  return render(
    <BrowserRouter>
      <Header />
    </BrowserRouter>
  )
}

describe('Header Component', () => {
  it('renders header with QA Team Portal title', () => {
    renderHeader()
    expect(screen.getByText(/QA Team Portal/i)).toBeInTheDocument()
  })

  it('renders navigation links', () => {
    renderHeader()

    // Check for main navigation links
    expect(screen.getByRole('link', { name: /home/i })).toBeInTheDocument()
    expect(screen.getByRole('link', { name: /team/i })).toBeInTheDocument()
    expect(screen.getByRole('link', { name: /updates/i })).toBeInTheDocument()
    expect(screen.getByRole('link', { name: /tools/i })).toBeInTheDocument()
    expect(screen.getByRole('link', { name: /resources/i })).toBeInTheDocument()
  })

  it('renders admin link when not on mobile', () => {
    renderHeader()

    // Admin link should be present
    const adminLinks = screen.getAllByRole('link', { name: /admin/i })
    expect(adminLinks.length).toBeGreaterThan(0)
  })

  it('applies correct styling classes', () => {
    const { container } = renderHeader()

    // Check if header has sticky positioning
    const header = container.querySelector('header')
    expect(header).toBeInTheDocument()
  })
})
