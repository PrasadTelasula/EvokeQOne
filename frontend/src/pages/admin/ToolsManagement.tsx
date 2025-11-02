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
import { toolsService } from '../../services/toolsService'
import { Tool, ToolCreate } from '../../types/tools.types'
import { formatDateTime } from '../../utils/formatters'
import { TOOL_CATEGORIES } from '../../utils/constants'
import { FileUploader } from '../../components/admin/FileUploader'
import { useToast } from '../../components/ui/use-toast'

export const ToolsManagement: FC = () => {
  const [tools, setTools] = useState<Tool[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [showDialog, setShowDialog] = useState(false)
  const [showDeleteDialog, setShowDeleteDialog] = useState(false)
  const [selectedTool, setSelectedTool] = useState<Tool | null>(null)
  const [formData, setFormData] = useState<Partial<ToolCreate>>({})
  const [submitting, setSubmitting] = useState(false)
  const { toast } = useToast()

  const fetchTools = async () => {
    try {
      const data = await toolsService.getAll()
      setTools(data)
      setError(null)
    } catch (err: any) {
      setError(err.response?.data?.message || 'Failed to load tools')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchTools()
  }, [])

  const handleCreate = () => {
    setSelectedTool(null)
    setFormData({
      name: '',
      category: 'automation',
      description: '',
      download_url: '',
      version: '',
      is_active: true,
    })
    setShowDialog(true)
  }

  const handleEdit = (tool: Tool) => {
    setSelectedTool(tool)
    setFormData({
      name: tool.name,
      category: tool.category,
      description: tool.description,
      download_url: tool.download_url,
      version: tool.version,
      icon_url: tool.icon_url,
      is_active: tool.is_active,
    })
    setShowDialog(true)
  }

  const handleDelete = (tool: Tool) => {
    setSelectedTool(tool)
    setShowDeleteDialog(true)
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setSubmitting(true)

    try {
      if (selectedTool) {
        await toolsService.update(selectedTool.id, formData)
        toast({ title: 'Success', description: 'Tool updated successfully' })
      } else {
        await toolsService.create(formData as ToolCreate)
        toast({ title: 'Success', description: 'Tool created successfully' })
      }
      setShowDialog(false)
      fetchTools()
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
    if (!selectedTool) return

    try {
      await toolsService.delete(selectedTool.id)
      toast({ title: 'Success', description: 'Tool deleted successfully' })
      setShowDeleteDialog(false)
      fetchTools()
    } catch (err: any) {
      toast({
        title: 'Error',
        description: err.response?.data?.message || 'Delete failed',
        variant: 'destructive',
      })
    }
  }

  const columns: Column<Tool>[] = [
    {
      key: 'name',
      label: 'Tool Name',
      render: (tool) => (
        <div className="flex items-center gap-3">
          {tool.icon_url && (
            <img src={tool.icon_url} alt={tool.name} className="w-8 h-8 object-contain" />
          )}
          <span className="font-medium">{tool.name}</span>
        </div>
      ),
    },
    {
      key: 'category',
      label: 'Category',
      render: (tool) => (
        <span className="px-2 py-1 rounded-full text-xs font-medium bg-blue-100 text-blue-700">
          {TOOL_CATEGORIES[tool.category].label}
        </span>
      ),
    },
    { key: 'version', label: 'Version' },
    {
      key: 'is_active',
      label: 'Status',
      render: (tool) => (
        <span
          className={`px-2 py-1 rounded-full text-xs font-medium ${
            tool.is_active ? 'bg-green-100 text-green-700' : 'bg-gray-100 text-gray-700'
          }`}
        >
          {tool.is_active ? 'Active' : 'Inactive'}
        </span>
      ),
    },
    { key: 'created_at', label: 'Created', render: (tool) => formatDateTime(tool.created_at) },
  ]

  return (
    <AdminLayout>
      <div className="space-y-6">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold text-gray-900">Tools Catalog</h1>
            <p className="text-gray-500 mt-2">Manage QA tools and resources</p>
          </div>
          <Button onClick={handleCreate}>
            <Plus className="w-4 h-4 mr-2" />
            Add Tool
          </Button>
        </div>

        {loading ? (
          <LoadingSpinner size="lg" />
        ) : error ? (
          <ErrorMessage message={error} />
        ) : (
          <DataTable
            columns={columns}
            data={tools}
            onEdit={handleEdit}
            onDelete={handleDelete}
            keyExtractor={(tool) => tool.id}
            emptyMessage="No tools found. Add your first QA tool."
          />
        )}
      </div>

      <Dialog open={showDialog} onOpenChange={setShowDialog}>
        <DialogContent className="max-w-2xl max-h-[90vh] overflow-y-auto">
          <DialogHeader>
            <DialogTitle>{selectedTool ? 'Edit Tool' : 'Add Tool'}</DialogTitle>
          </DialogHeader>
          <form onSubmit={handleSubmit} className="space-y-4">
            <div className="grid grid-cols-2 gap-4">
              <div className="space-y-2">
                <Label htmlFor="name">Tool Name *</Label>
                <Input
                  id="name"
                  value={formData.name || ''}
                  onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                  required
                />
              </div>
              <div className="space-y-2">
                <Label htmlFor="category">Category *</Label>
                <Select
                  value={formData.category}
                  onValueChange={(value: any) => setFormData({ ...formData, category: value })}
                >
                  <SelectTrigger>
                    <SelectValue />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="automation">Automation</SelectItem>
                    <SelectItem value="performance">Performance</SelectItem>
                    <SelectItem value="security">Security</SelectItem>
                  </SelectContent>
                </Select>
              </div>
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

            <div className="grid grid-cols-2 gap-4">
              <div className="space-y-2">
                <Label htmlFor="download_url">Download URL *</Label>
                <Input
                  id="download_url"
                  type="url"
                  value={formData.download_url || ''}
                  onChange={(e) => setFormData({ ...formData, download_url: e.target.value })}
                  required
                />
              </div>
              <div className="space-y-2">
                <Label htmlFor="version">Version</Label>
                <Input
                  id="version"
                  value={formData.version || ''}
                  onChange={(e) => setFormData({ ...formData, version: e.target.value })}
                  placeholder="e.g., 1.0.0"
                />
              </div>
            </div>

            <div className="space-y-2">
              <Label>Tool Icon</Label>
              <FileUploader
                type="tool"
                accept="image/*"
                currentFile={formData.icon_url}
                onUploadComplete={(url) => setFormData({ ...formData, icon_url: url })}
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
                {submitting ? 'Saving...' : selectedTool ? 'Update' : 'Create'}
              </Button>
            </div>
          </form>
        </DialogContent>
      </Dialog>

      <ConfirmDialog
        open={showDeleteDialog}
        onOpenChange={setShowDeleteDialog}
        title="Delete Tool"
        description={`Are you sure you want to delete "${selectedTool?.name}"? This action cannot be undone.`}
        onConfirm={confirmDelete}
        confirmText="Delete"
        variant="destructive"
      />
    </AdminLayout>
  )
}
