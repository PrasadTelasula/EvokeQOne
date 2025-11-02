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
import { updatesService } from '../../services/updatesService'
import { Update, UpdateCreate } from '../../types/updates.types'
import { formatDateTime } from '../../utils/formatters'
import { PRIORITY_LEVELS } from '../../utils/constants'
import { useToast } from '../../components/ui/use-toast'

export const UpdatesManagement: FC = () => {
  const [updates, setUpdates] = useState<Update[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [showDialog, setShowDialog] = useState(false)
  const [showDeleteDialog, setShowDeleteDialog] = useState(false)
  const [selectedUpdate, setSelectedUpdate] = useState<Update | null>(null)
  const [formData, setFormData] = useState<Partial<UpdateCreate>>({})
  const [submitting, setSubmitting] = useState(false)
  const { toast } = useToast()

  const fetchUpdates = async () => {
    try {
      const data = await updatesService.getAll()
      setUpdates(data)
      setError(null)
    } catch (err: any) {
      setError(err.response?.data?.message || 'Failed to load updates')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchUpdates()
  }, [])

  const handleCreate = () => {
    setSelectedUpdate(null)
    setFormData({
      title: '',
      content: '',
      priority: 'normal',
      is_active: true,
      start_date: new Date().toISOString().split('T')[0],
    })
    setShowDialog(true)
  }

  const handleEdit = (update: Update) => {
    setSelectedUpdate(update)
    setFormData({
      title: update.title,
      content: update.content,
      priority: update.priority,
      is_active: update.is_active,
      start_date: update.start_date.split('T')[0],
      end_date: update.end_date?.split('T')[0],
    })
    setShowDialog(true)
  }

  const handleDelete = (update: Update) => {
    setSelectedUpdate(update)
    setShowDeleteDialog(true)
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setSubmitting(true)

    try {
      if (selectedUpdate) {
        await updatesService.update(selectedUpdate.id, formData)
        toast({ title: 'Success', description: 'Update modified successfully' })
      } else {
        await updatesService.create(formData as UpdateCreate)
        toast({ title: 'Success', description: 'Update created successfully' })
      }
      setShowDialog(false)
      fetchUpdates()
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
    if (!selectedUpdate) return

    try {
      await updatesService.delete(selectedUpdate.id)
      toast({ title: 'Success', description: 'Update deleted successfully' })
      setShowDeleteDialog(false)
      fetchUpdates()
    } catch (err: any) {
      toast({
        title: 'Error',
        description: err.response?.data?.message || 'Delete failed',
        variant: 'destructive',
      })
    }
  }

  const columns: Column<Update>[] = [
    { key: 'title', label: 'Title' },
    {
      key: 'priority',
      label: 'Priority',
      render: (update) => (
        <span className={`font-medium ${PRIORITY_LEVELS[update.priority].color}`}>
          {PRIORITY_LEVELS[update.priority].label}
        </span>
      ),
    },
    {
      key: 'is_active',
      label: 'Status',
      render: (update) => (
        <span
          className={`px-2 py-1 rounded-full text-xs font-medium ${
            update.is_active ? 'bg-green-100 text-green-700' : 'bg-gray-100 text-gray-700'
          }`}
        >
          {update.is_active ? 'Active' : 'Inactive'}
        </span>
      ),
    },
    { key: 'start_date', label: 'Start Date', render: (update) => formatDateTime(update.start_date) },
    { key: 'created_at', label: 'Created', render: (update) => formatDateTime(update.created_at) },
  ]

  return (
    <AdminLayout>
      <div className="space-y-6">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold text-gray-900">Updates & Announcements</h1>
            <p className="text-gray-500 mt-2">Manage team updates and news</p>
          </div>
          <Button onClick={handleCreate}>
            <Plus className="w-4 h-4 mr-2" />
            Add Update
          </Button>
        </div>

        {loading ? (
          <LoadingSpinner size="lg" />
        ) : error ? (
          <ErrorMessage message={error} />
        ) : (
          <DataTable
            columns={columns}
            data={updates}
            onEdit={handleEdit}
            onDelete={handleDelete}
            keyExtractor={(update) => update.id}
            emptyMessage="No updates found. Create your first announcement."
          />
        )}
      </div>

      <Dialog open={showDialog} onOpenChange={setShowDialog}>
        <DialogContent className="max-w-2xl max-h-[90vh] overflow-y-auto">
          <DialogHeader>
            <DialogTitle>{selectedUpdate ? 'Edit Update' : 'Create Update'}</DialogTitle>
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
              <Label htmlFor="content">Content *</Label>
              <Textarea
                id="content"
                value={formData.content || ''}
                onChange={(e) => setFormData({ ...formData, content: e.target.value })}
                rows={5}
                required
              />
            </div>

            <div className="grid grid-cols-2 gap-4">
              <div className="space-y-2">
                <Label htmlFor="priority">Priority</Label>
                <Select
                  value={formData.priority}
                  onValueChange={(value: any) => setFormData({ ...formData, priority: value })}
                >
                  <SelectTrigger>
                    <SelectValue />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="normal">Normal</SelectItem>
                    <SelectItem value="high">High</SelectItem>
                    <SelectItem value="urgent">Urgent</SelectItem>
                  </SelectContent>
                </Select>
              </div>

              <div className="space-y-2">
                <Label htmlFor="start_date">Start Date *</Label>
                <Input
                  id="start_date"
                  type="date"
                  value={formData.start_date || ''}
                  onChange={(e) => setFormData({ ...formData, start_date: e.target.value })}
                  required
                />
              </div>
            </div>

            <div className="space-y-2">
              <Label htmlFor="end_date">End Date (Optional)</Label>
              <Input
                id="end_date"
                type="date"
                value={formData.end_date || ''}
                onChange={(e) => setFormData({ ...formData, end_date: e.target.value })}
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
                {submitting ? 'Saving...' : selectedUpdate ? 'Update' : 'Create'}
              </Button>
            </div>
          </form>
        </DialogContent>
      </Dialog>

      <ConfirmDialog
        open={showDeleteDialog}
        onOpenChange={setShowDeleteDialog}
        title="Delete Update"
        description={`Are you sure you want to delete "${selectedUpdate?.title}"? This action cannot be undone.`}
        onConfirm={confirmDelete}
        confirmText="Delete"
        variant="destructive"
      />
    </AdminLayout>
  )
}
