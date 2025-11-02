import { type FC, useRef, useState } from 'react'
import { Upload, X, File } from 'lucide-react'
import { cn } from '../../lib/utils'
import { uploadService } from '../../services/uploadService'
import { LoadingSpinner } from '../shared/LoadingSpinner'
import { formatFileSize } from '../../utils/formatters'
import { Button } from '../ui/button'

interface FileUploaderProps {
  onUploadComplete: (url: string) => void
  type: 'profile' | 'tool' | 'resource' | 'document'
  accept?: string
  maxSize?: number
  currentFile?: string
  className?: string
}

export const FileUploader: FC<FileUploaderProps> = ({
  onUploadComplete,
  type,
  accept = 'image/*,application/pdf,.doc,.docx,.ppt,.pptx',
  maxSize = 52428800, // 50MB
  currentFile,
  className,
}) => {
  const [isDragging, setIsDragging] = useState(false)
  const [uploading, setUploading] = useState(false)
  const [preview, setPreview] = useState<string | null>(currentFile || null)
  const [error, setError] = useState<string | null>(null)
  const fileInputRef = useRef<HTMLInputElement>(null)

  const handleFileSelect = async (file: File) => {
    setError(null)

    // Validate file
    const validation = uploadService.validateFile(file)
    if (!validation.valid) {
      setError(validation.error || 'Invalid file')
      return
    }

    setUploading(true)

    try {
      const response = await uploadService.uploadFile(file, type)
      setPreview(response.url)
      onUploadComplete(response.url)
    } catch (err: any) {
      setError(err.response?.data?.message || 'Upload failed')
    } finally {
      setUploading(false)
    }
  }

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault()
    setIsDragging(false)

    const file = e.dataTransfer.files[0]
    if (file) {
      handleFileSelect(file)
    }
  }

  const handleDragOver = (e: React.DragEvent) => {
    e.preventDefault()
    setIsDragging(true)
  }

  const handleDragLeave = () => {
    setIsDragging(false)
  }

  const handleClick = () => {
    fileInputRef.current?.click()
  }

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0]
    if (file) {
      handleFileSelect(file)
    }
  }

  const handleRemove = async () => {
    if (preview) {
      try {
        await uploadService.deleteFile(preview)
      } catch (err) {
        console.error('Failed to delete file:', err)
      }
    }
    setPreview(null)
    onUploadComplete('')
    if (fileInputRef.current) {
      fileInputRef.current.value = ''
    }
  }

  return (
    <div className={className}>
      <input
        ref={fileInputRef}
        type="file"
        accept={accept}
        onChange={handleFileChange}
        className="hidden"
      />

      {preview ? (
        <div className="relative border-2 border-gray-200 rounded-lg p-4">
          {preview.match(/\.(jpg|jpeg|png|gif|svg)$/i) ? (
            <img src={preview} alt="Preview" className="w-full h-48 object-cover rounded" />
          ) : (
            <div className="flex items-center gap-3 p-4 bg-gray-50 rounded">
              <File className="w-8 h-8 text-gray-400" />
              <div className="flex-1">
                <p className="text-sm font-medium text-gray-900">File uploaded</p>
                <p className="text-xs text-gray-500">{preview.split('/').pop()}</p>
              </div>
            </div>
          )}
          <Button
            onClick={handleRemove}
            variant="destructive"
            size="sm"
            className="absolute top-2 right-2"
          >
            <X className="w-4 h-4" />
          </Button>
        </div>
      ) : (
        <div
          onClick={handleClick}
          onDrop={handleDrop}
          onDragOver={handleDragOver}
          onDragLeave={handleDragLeave}
          className={cn(
            'border-2 border-dashed rounded-lg p-8 text-center cursor-pointer transition-colors',
            isDragging
              ? 'border-primary bg-primary/5'
              : 'border-gray-300 hover:border-primary hover:bg-gray-50',
            uploading && 'pointer-events-none opacity-50'
          )}
        >
          {uploading ? (
            <LoadingSpinner text="Uploading..." />
          ) : (
            <>
              <Upload className="w-12 h-12 text-gray-400 mx-auto mb-4" />
              <p className="text-sm font-medium text-gray-900 mb-1">
                Click to upload or drag and drop
              </p>
              <p className="text-xs text-gray-500">
                Maximum file size: {formatFileSize(maxSize)}
              </p>
            </>
          )}
        </div>
      )}

      {error && <p className="mt-2 text-sm text-red-600">{error}</p>}
    </div>
  )
}
