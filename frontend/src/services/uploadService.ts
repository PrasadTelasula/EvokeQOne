import api from './api'

interface UploadResponse {
  url: string
  filename: string
  size: number
  type: string
}

export const uploadService = {
  async uploadFile(
    file: File,
    type: 'profile' | 'tool' | 'resource' | 'document'
  ): Promise<UploadResponse> {
    const formData = new FormData()
    formData.append('file', file)
    formData.append('type', type)

    const response = await api.post<UploadResponse>('/admin/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    })

    return response.data
  },

  async deleteFile(url: string): Promise<void> {
    await api.delete('/admin/upload', { data: { url } })
  },

  validateFile(file: File): { valid: boolean; error?: string } {
    const maxSize = Number(import.meta.env.VITE_FILE_UPLOAD_MAX_SIZE) || 52428800 // 50MB
    const allowedTypes = [
      'image/jpeg',
      'image/png',
      'image/svg+xml',
      'application/pdf',
      'application/vnd.openxmlformats-officedocument.presentationml.presentation',
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
      'video/mp4',
    ]

    if (file.size > maxSize) {
      return {
        valid: false,
        error: `File size must be less than ${Math.round(maxSize / 1024 / 1024)}MB`,
      }
    }

    if (!allowedTypes.includes(file.type)) {
      return {
        valid: false,
        error: 'File type not allowed. Allowed: JPG, PNG, SVG, PDF, PPTX, DOCX, MP4',
      }
    }

    return { valid: true }
  },
}
