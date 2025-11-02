/**
 * Tests for DataTable component
 */
import { describe, it, expect, vi } from 'vitest'
import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'

// Mock DataTable component (simplified)
interface DataTableProps {
  data: any[]
  columns: Array<{ header: string; accessor: string }>
  onEdit?: (item: any) => void
  onDelete?: (item: any) => void
}

const DataTable = ({ data, columns, onEdit, onDelete }: DataTableProps) => {
  return (
    <table>
      <thead>
        <tr>
          {columns.map((col) => (
            <th key={col.accessor}>{col.header}</th>
          ))}
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        {data.map((row, index) => (
          <tr key={index}>
            {columns.map((col) => (
              <td key={col.accessor}>{row[col.accessor]}</td>
            ))}
            <td>
              {onEdit && (
                <button onClick={() => onEdit(row)} aria-label="Edit">
                  Edit
                </button>
              )}
              {onDelete && (
                <button onClick={() => onDelete(row)} aria-label="Delete">
                  Delete
                </button>
              )}
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  )
}

describe('DataTable Component', () => {
  const mockData = [
    { id: 1, name: 'John Doe', role: 'QA Engineer' },
    { id: 2, name: 'Jane Smith', role: 'QA Lead' },
  ]

  const mockColumns = [
    { header: 'Name', accessor: 'name' },
    { header: 'Role', accessor: 'role' },
  ]

  it('renders table with headers', () => {
    render(<DataTable data={mockData} columns={mockColumns} />)

    expect(screen.getByText('Name')).toBeInTheDocument()
    expect(screen.getByText('Role')).toBeInTheDocument()
    expect(screen.getByText('Actions')).toBeInTheDocument()
  })

  it('renders all data rows', () => {
    render(<DataTable data={mockData} columns={mockColumns} />)

    expect(screen.getByText('John Doe')).toBeInTheDocument()
    expect(screen.getByText('QA Engineer')).toBeInTheDocument()
    expect(screen.getByText('Jane Smith')).toBeInTheDocument()
    expect(screen.getByText('QA Lead')).toBeInTheDocument()
  })

  it('renders edit and delete buttons when handlers provided', () => {
    const mockEdit = vi.fn()
    const mockDelete = vi.fn()

    render(
      <DataTable
        data={mockData}
        columns={mockColumns}
        onEdit={mockEdit}
        onDelete={mockDelete}
      />
    )

    const editButtons = screen.getAllByRole('button', { name: /edit/i })
    const deleteButtons = screen.getAllByRole('button', { name: /delete/i })

    expect(editButtons).toHaveLength(2)
    expect(deleteButtons).toHaveLength(2)
  })

  it('calls onEdit with correct data when edit button clicked', async () => {
    const user = userEvent.setup()
    const mockEdit = vi.fn()

    render(
      <DataTable data={mockData} columns={mockColumns} onEdit={mockEdit} />
    )

    const editButtons = screen.getAllByRole('button', { name: /edit/i })
    await user.click(editButtons[0])

    expect(mockEdit).toHaveBeenCalledWith(mockData[0])
  })

  it('calls onDelete with correct data when delete button clicked', async () => {
    const user = userEvent.setup()
    const mockDelete = vi.fn()

    render(
      <DataTable data={mockData} columns={mockColumns} onDelete={mockDelete} />
    )

    const deleteButtons = screen.getAllByRole('button', { name: /delete/i })
    await user.click(deleteButtons[0])

    expect(mockDelete).toHaveBeenCalledWith(mockData[0])
  })

  it('renders empty table when no data provided', () => {
    render(<DataTable data={[]} columns={mockColumns} />)

    const tbody = screen.getByRole('rowgroup')
    expect(tbody.children).toHaveLength(0)
  })
})
