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
import { researchService } from '../../services/researchService'
import { Research, ResearchCreate } from '../../types/research.types'
import { formatDateTime } from '../../utils/formatters'
import { RESEARCH_STATUSES } from '../../utils/constants'
import { useToast } from '../../components/ui/use-toast'

export const ResearchManagement: FC = () => {
  const [research, setResearch] = useState<Research[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [showDialog, setShowDialog] = useState(false)
  const [showDeleteDialog, setShowDeleteDialog] = useState(false)
  const [selectedResearch, setSelectedResearch] = useState<Research | null>(null)
  const [formData, setFormData] = useState<Partial<ResearchCreate>>({})
  const [submitting, setSubmitting] = useState(false)
  const { toast } = useToast()

  const fetchResearch = async () => {
    try {
      const data = await researchService.getAll()
      setResearch(data)
      setError(null)
    } catch (err: any) {
      setError(err.response?.data?.message || 'Failed to load research')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchResearch()
  }, [])

  const handleCreate = () => {
    setSelectedResearch(null)
    setFormData({
      title: '',
      description: '',
      status: 'planned',
      lead_researcher: '',
      tags: [],
      is_active: true,
    })
    setShowDialog(true)
  }

  const handleEdit = (item: Research) => {
    setSelectedResearch(item)
    setFormData({
      title: item.title,
      description: item.description,
      status: item.status,
      lead_researcher: item.lead_researcher,
      tags: item.tags,
      document_url: item.document_url,
      is_active: item.is_active,
    })
    setShowDialog(true)
  }

  const handleDelete = (item: Research) => {
    setSelectedResearch(item)
    setShowDeleteDialog(true)
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setSubmitting(true)

    try {
      if (selectedResearch) {
        await researchService.update(selectedResearch.id, formData)
        toast({ title: 'Success', description: 'Research updated successfully' })
      } else {
        await researchService.create(formData as ResearchCreate)
        toast({ title: 'Success', description: 'Research created successfully' })
      }
      setShowDialog(false)
      fetchResearch()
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
    if (!selectedResearch) return

    try {
      await researchService.delete(selectedResearch.id)
      toast({ title: 'Success', description: 'Research deleted successfully' })
      setShowDeleteDialog(false)
      fetchResearch()
    } catch (err: any) {
      toast({
        title: 'Error',
        description: err.response?.data?.message || 'Delete failed',
        variant: 'destructive',
      })
    }
  }

  const columns: Column<Research>[] = [
    { key: 'title', label: 'Title' },
    {
      key: 'status',
      label: 'Status',
      render: (item) => (
        <span className={`px-2 py-1 rounded-full text-xs font-medium ${RESEARCH_STATUSES[item.status].color}`}>
          {RESEARCH_STATUSES[item.status].label}
        </span>
      ),
    },
    { key: 'lead_researcher', label: 'Lead Researcher' },
    {
      key: 'tags',
      label: 'Tags',
      render: (item) => (
        <div className="flex gap-1 flex-wrap">
          {item.tags?.slice(0, 2).map((tag, i) => (
            <span key={i} className="px-2 py-1 bg-gray-100 text-gray-700 text-xs rounded">
              {tag}
            </span>
          ))}
        </div>
      ),
    },
    {
      key: 'is_active',
      label: 'Active',
      render: (item) => (
        <span
          className={`px-2 py-1 rounded-full text-xs font-medium ${
            item.is_active ? 'bg-green-100 text-green-700' : 'bg-gray-100 text-gray-700'
          }`}
        >
          {item.is_active ? 'Active' : 'Inactive'}
        </span>
      ),
    },
    { key: 'created_at', label: 'Created', render: (item) => formatDateTime(item.created_at) },
  ]

  return (
    <AdminLayout>
      <div className="space-y-6">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold text-gray-900">Research Topics</h1>
            <p className="text-gray-500 mt-2">Manage research initiatives and topics</p>
          </div>
          <Button onClick={handleCreate}>
            <Plus className="w-4 h-4 mr-2" />
            Add Research
          </Button>
        </div>

        {loading ? (
          <LoadingSpinner size="lg" />
        ) : error ? (
          <ErrorMessage message={error} />
        ) : (
          <DataTable
            columns={columns}
            data={research}
            onEdit={handleEdit}
            onDelete={handleDelete}
            keyExtractor={(item) => item.id}
            emptyMessage="No research topics found. Create your first research topic."
          />
        )}
      </div>

      <Dialog open={showDialog} onOpenChange={setShowDialog}>
        <DialogContent className="max-w-2xl max-h-[90vh] overflow-y-auto">
          <DialogHeader>
            <DialogTitle>{selectedResearch ? 'Edit Research' : 'Add Research'}</DialogTitle>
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
                rows={4}
                required
              />
            </div>

            <div className="grid grid-cols-2 gap-4">
              <div className="space-y-2">
                <Label htmlFor="status">Status *</Label>
                <Select
                  value={formData.status}
                  onValueChange={(value: any) => setFormData({ ...formData, status: value })}
                >
                  <SelectTrigger>
                    <SelectValue />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="planned">Planned</SelectItem>
                    <SelectItem value="ongoing">Ongoing</SelectItem>
                    <SelectItem value="completed">Completed</SelectItem>
                  </SelectContent>
                </Select>
              </div>

              <div className="space-y-2">
                <Label htmlFor="lead_researcher">Lead Researcher *</Label>
                <Input
                  id="lead_researcher"
                  value={formData.lead_researcher || ''}
                  onChange={(e) =>
                    setFormData({ ...formData, lead_researcher: e.target.value })
                  }
                  required
                />
              </div>
            </div>

            <div className="space-y-2">
              <Label htmlFor="document_url">Document URL (Optional)</Label>
              <Input
                id="document_url"
                type="url"
                value={formData.document_url || ''}
                onChange={(e) => setFormData({ ...formData, document_url: e.target.value })}
                placeholder="https://..."
              />
            </div>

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
                placeholder="AI, automation, performance"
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
                {submitting ? 'Saving...' : selectedResearch ? 'Update' : 'Create'}
              </Button>
            </div>
          </form>
        </DialogContent>
      </Dialog>

      <ConfirmDialog
        open={showDeleteDialog}
        onOpenChange={setShowDeleteDialog}
        title="Delete Research"
        description={`Are you sure you want to delete "${selectedResearch?.title}"? This action cannot be undone.`}
        onConfirm={confirmDelete}
        confirmText="Delete"
        variant="destructive"
      />
    </AdminLayout>
  )
}
