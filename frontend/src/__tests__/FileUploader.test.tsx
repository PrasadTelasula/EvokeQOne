/**
 * Tests for FileUploader component
 */
import { describe, it, expect, vi } from 'vitest'
import { render, screen, waitFor } from '@testing-library/react'
import userEvent from '@testing-library/user-event'

// Mock FileUploader component
interface FileUploaderProps {
  onUpload: (file: File) => Promise<void>
  acceptedTypes?: string[]
  maxSize?: number
}

const FileUploader = ({
  onUpload,
  acceptedTypes = ['.pdf', '.pptx', '.docx', '.mp4', '.jpg', '.png'],
  maxSize = 50 * 1024 * 1024, // 50MB
}: FileUploaderProps) => {
  const [error, setError] = React.useState<string | null>(null)
  const [uploading, setUploading] = React.useState(false)

  const handleFileChange = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0]
    if (!file) return

    setError(null)

    // Validate file size
    if (file.size > maxSize) {
      setError(`File size exceeds ${maxSize / 1024 / 1024}MB limit`)
      return
    }

    // Validate file type
    const extension = '.' + file.name.split('.').pop()?.toLowerCase()
    if (!acceptedTypes.includes(extension)) {
      setError('Invalid file type')
      return
    }

    setUploading(true)
    try {
      await onUpload(file)
    } catch (err) {
      setError('Upload failed')
    } finally {
      setUploading(false)
    }
  }

  return (
    <div>
      <input
        type="file"
        onChange={handleFileChange}
        accept={acceptedTypes.join(',')}
        aria-label="File upload"
        disabled={uploading}
      />
      {uploading && <p>Uploading...</p>}
      {error && <p role="alert">{error}</p>}
    </div>
  )
}

// Import React for useState
import React from 'react'

describe('FileUploader Component', () => {
  it('renders file input', () => {
    const mockUpload = vi.fn()
    render(<FileUploader onUpload={mockUpload} />)

    expect(screen.getByLabelText(/file upload/i)).toBeInTheDocument()
  })

  it('accepts specified file types', () => {
    const mockUpload = vi.fn()
    const acceptedTypes = ['.pdf', '.docx']

    render(<FileUploader onUpload={mockUpload} acceptedTypes={acceptedTypes} />)

    const input = screen.getByLabelText(/file upload/i) as HTMLInputElement
    expect(input.accept).toBe('.pdf,.docx')
  })

  it('shows error for file exceeding size limit', async () => {
    const user = userEvent.setup()
    const mockUpload = vi.fn()

    render(<FileUploader onUpload={mockUpload} maxSize={1024 * 1024} />)

    const input = screen.getByLabelText(/file upload/i)

    // Create a large file (2MB)
    const largeFile = new File(['a'.repeat(2 * 1024 * 1024)], 'large.pdf', {
      type: 'application/pdf',
    })

    await user.upload(input, largeFile)

    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent(/exceeds.*limit/i)
    })

    expect(mockUpload).not.toHaveBeenCalled()
  })

  it('shows error for invalid file type', async () => {
    const user = userEvent.setup()
    const mockUpload = vi.fn()

    render(<FileUploader onUpload={mockUpload} acceptedTypes={['.pdf']} />)

    const input = screen.getByLabelText(/file upload/i)

    // Create an invalid file type
    const invalidFile = new File(['content'], 'malware.exe', {
      type: 'application/x-msdownload',
    })

    await user.upload(input, invalidFile)

    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent(/invalid file type/i)
    })

    expect(mockUpload).not.toHaveBeenCalled()
  })

  it('calls onUpload for valid file', async () => {
    const user = userEvent.setup()
    const mockUpload = vi.fn().mockResolvedValue(undefined)

    render(<FileUploader onUpload={mockUpload} />)

    const input = screen.getByLabelText(/file upload/i)

    // Create a valid file
    const validFile = new File(['content'], 'document.pdf', {
      type: 'application/pdf',
    })

    await user.upload(input, validFile)

    await waitFor(() => {
      expect(mockUpload).toHaveBeenCalledWith(validFile)
    })
  })

  it('shows uploading state during upload', async () => {
    const user = userEvent.setup()
    const mockUpload = vi.fn(
      () => new Promise((resolve) => setTimeout(resolve, 100))
    )

    render(<FileUploader onUpload={mockUpload} />)

    const input = screen.getByLabelText(/file upload/i)

    const validFile = new File(['content'], 'document.pdf', {
      type: 'application/pdf',
    })

    await user.upload(input, validFile)

    expect(screen.getByText(/uploading/i)).toBeInTheDocument()

    await waitFor(
      () => {
        expect(screen.queryByText(/uploading/i)).not.toBeInTheDocument()
      },
      { timeout: 200 }
    )
  })

  it('disables input during upload', async () => {
    const user = userEvent.setup()
    const mockUpload = vi.fn(
      () => new Promise((resolve) => setTimeout(resolve, 100))
    )

    render(<FileUploader onUpload={mockUpload} />)

    const input = screen.getByLabelText(/file upload/i) as HTMLInputElement

    const validFile = new File(['content'], 'document.pdf', {
      type: 'application/pdf',
    })

    expect(input.disabled).toBe(false)

    await user.upload(input, validFile)

    expect(input.disabled).toBe(true)

    await waitFor(
      () => {
        expect(input.disabled).toBe(false)
      },
      { timeout: 200 }
    )
  })

  it('shows error when upload fails', async () => {
    const user = userEvent.setup()
    const mockUpload = vi.fn().mockRejectedValue(new Error('Upload failed'))

    render(<FileUploader onUpload={mockUpload} />)

    const input = screen.getByLabelText(/file upload/i)

    const validFile = new File(['content'], 'document.pdf', {
      type: 'application/pdf',
    })

    await user.upload(input, validFile)

    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent(/upload failed/i)
    })
  })
})
