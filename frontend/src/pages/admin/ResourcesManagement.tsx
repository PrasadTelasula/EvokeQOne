import { type FC, useEffect, useState } from 'react'
import { AdminLayout } from '../../components/layout/AdminLayout'
import { Button } from '../../components/ui/button'
import { Plus } from 'lucide-react'
import { DataTable, Column } from '../../components/admin/DataTable'
import { LoadingSpinner } from '../../components/shared/LoadingSpinner'
import { ErrorMessage } from '../../components/shared/ErrorMessage'
import { ConfirmDialog } from '../../components/shared/ConfirmDialog'
import { Dialog, DialogContent, DialogHeader, DialogTitle } from '../../components/ui/dialog'
import { Input } from '../../components/ui/input'
import { Label } from '../../components/ui/label'
import { Textarea } from '../../components/ui/textarea'
import { Switch } from '../../components/ui/switch'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '../../components/ui/select'
import { resourcesService } from '../../services/resourcesService'
import { Resource, ResourceCreate } from '../../types/resources.types'
import { formatDateTime } from '../../utils/formatters'
import { RESOURCE_TYPES } from '../../utils/constants'
import { FileUploader } from '../../components/admin/FileUploader'
import { useToast } from '../../components/ui/use-toast'

export const ResourcesManagement: FC = () => {
  const [resources, setResources] = useState<Resource[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [showDialog, setShowDialog] = useState(false)
  const [showDeleteDialog, setShowDeleteDialog] = useState(false)
  const [selectedResource, setSelectedResource] = useState<Resource | null>(null)
  const [formData, setFormData] = useState<Partial<ResourceCreate>>({})
  const [submitting, setSubmitting] = useState(false)
  const { toast } = useToast()

  const fetchResources = async () => {
    try {
      const data = await resourcesService.getAll()
      setResources(data)
      setError(null)
    } catch (err: any) {
      setError(err.response?.data?.message || 'Failed to load resources')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchResources()
  }, [])

  const handleCreate = () => {
    setSelectedResource(null)
    setFormData({
      title: '',
      description: '',
      resource_type: 'document',
      file_url: '',
      tags: [],
      is_active: true,
    })
    setShowDialog(true)
  }

  const handleEdit = (resource: Resource) => {
    setSelectedResource(resource)
    setFormData({
      title: resource.title,
      description: resource.description,
      resource_type: resource.resource_type,
      file_url: resource.file_url,
      thumbnail_url: resource.thumbnail_url,
      tags: resource.tags,
      is_active: resource.is_active,
    })
    setShowDialog(true)
  }

  const handleDelete = (resource: Resource) => {
    setSelectedResource(resource)
    setShowDeleteDialog(true)
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setSubmitting(true)

    try {
      if (selectedResource) {
        await resourcesService.update(selectedResource.id, formData)
        toast({ title: 'Success', description: 'Resource updated successfully' })
      } else {
        await resourcesService.create(formData as ResourceCreate)
        toast({ title: 'Success', description: 'Resource created successfully' })
      }
      setShowDialog(false)
      fetchResources()
    } catch (err: any) {
      toast({
        title: 'Error',
        description: err.response?.data?.message || 'Operation failed',
        variant: 'destructive',
      })
    } finally {
      setSubmitting(false)
    }
  }

  const confirmDelete = async () => {
    if (!selectedResource) return

    try {
      await resourcesService.delete(selectedResource.id)
      toast({ title: 'Success', description: 'Resource deleted successfully' })
      setShowDeleteDialog(false)
      fetchResources()
    } catch (err: any) {
      toast({
        title: 'Error',
        description: err.response?.data?.message || 'Delete failed',
        variant: 'destructive',
      })
    }
  }

  const columns: Column<Resource>[] = [
    { key: 'title', label: 'Title' },
    {
      key: 'resource_type',
      label: 'Type',
      render: (resource) => (
        <span className="px-2 py-1 rounded-full text-xs font-medium bg-purple-100 text-purple-700">
          {RESOURCE_TYPES[resource.resource_type].label}
        </span>
      ),
    },
    {
      key: 'tags',
      label: 'Tags',
      render: (resource) => (
        <div className="flex gap-1 flex-wrap">
          {resource.tags?.slice(0, 3).map((tag, i) => (
            <span key={i} className="px-2 py-1 bg-gray-100 text-gray-700 text-xs rounded">
              {tag}
            </span>
          ))}
        </div>
      ),
    },
    {
      key: 'is_active',
      label: 'Status',
      render: (resource) => (
        <span
          className={`px-2 py-1 rounded-full text-xs font-medium ${
            resource.is_active ? 'bg-green-100 text-green-700' : 'bg-gray-100 text-gray-700'
          }`}
        >
          {resource.is_active ? 'Active' : 'Inactive'}
        </span>
      ),
    },
    {
      key: 'created_at',
      label: 'Created',
      render: (resource) => formatDateTime(resource.created_at),
    },
  ]

  return (
    <AdminLayout>
      <div className="space-y-6">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold text-gray-900">Resources Library</h1>
            <p className="text-gray-500 mt-2">Manage training materials and documentation</p>
          </div>
          <Button onClick={handleCreate}>
            <Plus className="w-4 h-4 mr-2" />
            Add Resource
          </Button>
        </div>

        {loading ? (
          <LoadingSpinner size="lg" />
        ) : error ? (
          <ErrorMessage message={error} />
        ) : (
          <DataTable
            columns={columns}
            data={resources}
            onEdit={handleEdit}
            onDelete={handleDelete}
            keyExtractor={(resource) => resource.id}
            emptyMessage="No resources found. Add your first training resource."
          />
        )}
      </div>

      <Dialog open={showDialog} onOpenChange={setShowDialog}>
        <DialogContent className="max-w-2xl max-h-[90vh] overflow-y-auto">
          <DialogHeader>
            <DialogTitle>{selectedResource ? 'Edit Resource' : 'Add Resource'}</DialogTitle>
          </DialogHeader>
          <form onSubmit={handleSubmit} className="space-y-4">
            <div className="space-y-2">
              <Label htmlFor="title">Title *</Label>
              <Input
                id="title"
                value={formData.title || ''}
                onChange={(e) => setFormData({ ...formData, title: e.target.value })}
                required
              />
            </div>

            <div className="space-y-2">
              <Label htmlFor="description">Description *</Label>
              <Textarea
                id="description"
                value={formData.description || ''}
                onChange={(e) => setFormData({ ...formData, description: e.target.value })}
                rows={3}
                required
              />
            </div>

            <div className="space-y-2">
              <Label htmlFor="resource_type">Resource Type *</Label>
              <Select
                value={formData.resource_type}
                onValueChange={(value: any) => setFormData({ ...formData, resource_type: value })}
              >
                <SelectTrigger>
                  <SelectValue />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="presentation">Presentation</SelectItem>
                  <SelectItem value="video">Video</SelectItem>
                  <SelectItem value="document">Document</SelectItem>
                  <SelectItem value="link">Link</SelectItem>
                </SelectContent>
              </Select>
            </div>

            {formData.resource_type === 'link' ? (
              <div className="space-y-2">
                <Label htmlFor="file_url">URL *</Label>
                <Input
                  id="file_url"
                  type="url"
                  value={formData.file_url || ''}
                  onChange={(e) => setFormData({ ...formData, file_url: e.target.value })}
                  required
                />
              </div>
            ) : (
              <div className="space-y-2">
                <Label>Upload File *</Label>
                <FileUploader
                  type="resource"
                  currentFile={formData.file_url}
                  onUploadComplete={(url) => setFormData({ ...formData, file_url: url })}
                />
              </div>
            )}

            <div className="space-y-2">
              <Label htmlFor="tags">Tags (comma-separated)</Label>
              <Input
                id="tags"
                value={formData.tags?.join(', ') || ''}
                onChange={(e) =>
                  setFormData({
                    ...formData,
                    tags: e.target.value.split(',').map((t) => t.trim()),
                  })
                }
                placeholder="training, automation, best-practices"
              />
            </div>

            <div className="flex items-center space-x-2">
              <Switch
                id="is_active"
                checked={formData.is_active}
                onCheckedChange={(checked) => setFormData({ ...formData, is_active: checked })}
              />
              <Label htmlFor="is_active">Active</Label>
            </div>

            <div className="flex justify-end gap-3 pt-4">
              <Button
                type="button"
                variant="outline"
                onClick={() => setShowDialog(false)}
                disabled={submitting}
              >
                Cancel
              </Button>
              <Button type="submit" disabled={submitting}>
                {submitting ? 'Saving...' : selectedResource ? 'Update' : 'Create'}
              </Button>
            </div>
          </form>
        </DialogContent>
      </Dialog>

      <ConfirmDialog
        open={showDeleteDialog}
        onOpenChange={setShowDeleteDialog}
        title="Delete Resource"
        description={`Are you sure you want to delete "${selectedResource?.title}"? This action cannot be undone.`}
        onConfirm={confirmDelete}
        confirmText="Delete"
        variant="destructive"
      />
    </AdminLayout>
  )
}
