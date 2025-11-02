/**
 * Tests for Dashboard component
 */
import { describe, it, expect, vi } from 'vitest'
import { render, screen } from '@testing-library/react'
import { BrowserRouter } from 'react-router-dom'
import Dashboard from '@/pages/admin/Dashboard'

// Mock auth context
vi.mock('@/contexts/AuthContext', () => ({
  useAuth: () => ({
    user: {
      email: 'admin@evoketech.com',
      full_name: 'Admin User',
      role: 'admin',
    },
  }),
}))

const renderDashboard = () => {
  return render(
    <BrowserRouter>
      <Dashboard />
    </BrowserRouter>
  )
}

describe('Dashboard Component', () => {
  it('renders dashboard heading', () => {
    renderDashboard()

    expect(screen.getByRole('heading', { name: /dashboard/i })).toBeInTheDocument()
  })

  it('displays welcome message', () => {
    renderDashboard()

    expect(screen.getByText(/welcome/i)).toBeInTheDocument()
  })

  it('shows dashboard statistics cards', () => {
    renderDashboard()

    // Check for stat cards
    expect(screen.getByText(/team members/i)).toBeInTheDocument()
    expect(screen.getByText(/updates/i)).toBeInTheDocument()
    expect(screen.getByText(/tools/i)).toBeInTheDocument()
    expect(screen.getByText(/resources/i)).toBeInTheDocument()
  })

  it('displays quick action links', () => {
    renderDashboard()

    // Check for action links/buttons
    const links = screen.getAllByRole('link')
    expect(links.length).toBeGreaterThan(0)
  })
})
