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
import { teamService } from '../../services/teamService'
import { TeamMember, TeamMemberCreate } from '../../types/team.types'
import { formatDateTime } from '../../utils/formatters'
import { FileUploader } from '../../components/admin/FileUploader'
import { useToast } from '../../components/ui/use-toast'

export const TeamManagement: FC = () => {
  const [members, setMembers] = useState<TeamMember[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [showDialog, setShowDialog] = useState(false)
  const [showDeleteDialog, setShowDeleteDialog] = useState(false)
  const [selectedMember, setSelectedMember] = useState<TeamMember | null>(null)
  const [formData, setFormData] = useState<Partial<TeamMemberCreate>>({})
  const [submitting, setSubmitting] = useState(false)
  const { toast } = useToast()

  const fetchMembers = async () => {
    try {
      const data = await teamService.getAll()
      setMembers(data)
      setError(null)
    } catch (err: any) {
      setError(err.response?.data?.message || 'Failed to load team members')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchMembers()
  }, [])

  const handleCreate = () => {
    setSelectedMember(null)
    setFormData({
      full_name: '',
      role_title: '',
      email: '',
      bio: '',
      linkedin_url: '',
      is_active: true,
    })
    setShowDialog(true)
  }

  const handleEdit = (member: TeamMember) => {
    setSelectedMember(member)
    setFormData({
      full_name: member.full_name,
      role_title: member.role_title,
      email: member.email,
      bio: member.bio,
      linkedin_url: member.linkedin_url,
      profile_photo_url: member.profile_photo_url,
      is_active: member.is_active,
    })
    setShowDialog(true)
  }

  const handleDelete = (member: TeamMember) => {
    setSelectedMember(member)
    setShowDeleteDialog(true)
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setSubmitting(true)

    try {
      if (selectedMember) {
        await teamService.update(selectedMember.id, formData)
        toast({
          title: 'Success',
          description: 'Team member updated successfully',
        })
      } else {
        await teamService.create(formData as TeamMemberCreate)
        toast({
          title: 'Success',
          description: 'Team member created successfully',
        })
      }
      setShowDialog(false)
      fetchMembers()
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
    if (!selectedMember) return

    try {
      await teamService.delete(selectedMember.id)
      toast({
        title: 'Success',
        description: 'Team member deleted successfully',
      })
      setShowDeleteDialog(false)
      fetchMembers()
    } catch (err: any) {
      toast({
        title: 'Error',
        description: err.response?.data?.message || 'Delete failed',
        variant: 'destructive',
      })
    }
  }

  const columns: Column<TeamMember>[] = [
    {
      key: 'full_name',
      label: 'Name',
      render: (member) => (
        <div className="flex items-center gap-3">
          {member.profile_photo_url ? (
            <img
              src={member.profile_photo_url}
              alt={member.full_name}
              className="w-10 h-10 rounded-full object-cover"
            />
          ) : (
            <div className="w-10 h-10 rounded-full bg-gray-200 flex items-center justify-center text-gray-600 font-medium">
              {member.full_name.charAt(0)}
            </div>
          )}
          <span className="font-medium">{member.full_name}</span>
        </div>
      ),
    },
    { key: 'role_title', label: 'Role' },
    { key: 'email', label: 'Email' },
    {
      key: 'is_active',
      label: 'Status',
      render: (member) => (
        <span
          className={`px-2 py-1 rounded-full text-xs font-medium ${
            member.is_active
              ? 'bg-green-100 text-green-700'
              : 'bg-gray-100 text-gray-700'
          }`}
        >
          {member.is_active ? 'Active' : 'Inactive'}
        </span>
      ),
    },
    {
      key: 'created_at',
      label: 'Created',
      render: (member) => formatDateTime(member.created_at),
    },
  ]

  return (
    <AdminLayout>
      <div className="space-y-6">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold text-gray-900">Team Members</h1>
            <p className="text-gray-500 mt-2">Manage your QA team member profiles</p>
          </div>
          <Button onClick={handleCreate}>
            <Plus className="w-4 h-4 mr-2" />
            Add Member
          </Button>
        </div>

        {loading ? (
          <LoadingSpinner size="lg" />
        ) : error ? (
          <ErrorMessage message={error} />
        ) : (
          <DataTable
            columns={columns}
            data={members}
            onEdit={handleEdit}
            onDelete={handleDelete}
            keyExtractor={(member) => member.id}
            emptyMessage="No team members found. Create your first team member profile."
          />
        )}
      </div>

      {/* Create/Edit Dialog */}
      <Dialog open={showDialog} onOpenChange={setShowDialog}>
        <DialogContent className="max-w-2xl max-h-[90vh] overflow-y-auto">
          <DialogHeader>
            <DialogTitle>
              {selectedMember ? 'Edit Team Member' : 'Add Team Member'}
            </DialogTitle>
          </DialogHeader>
          <form onSubmit={handleSubmit} className="space-y-4">
            <div className="grid grid-cols-2 gap-4">
              <div className="space-y-2">
                <Label htmlFor="full_name">Full Name *</Label>
                <Input
                  id="full_name"
                  value={formData.full_name || ''}
                  onChange={(e) => setFormData({ ...formData, full_name: e.target.value })}
                  required
                />
              </div>
              <div className="space-y-2">
                <Label htmlFor="role_title">Role Title *</Label>
                <Input
                  id="role_title"
                  value={formData.role_title || ''}
                  onChange={(e) => setFormData({ ...formData, role_title: e.target.value })}
                  required
                />
              </div>
            </div>

            <div className="space-y-2">
              <Label htmlFor="email">Email *</Label>
              <Input
                id="email"
                type="email"
                value={formData.email || ''}
                onChange={(e) => setFormData({ ...formData, email: e.target.value })}
                required
              />
            </div>

            <div className="space-y-2">
              <Label htmlFor="bio">Bio</Label>
              <Textarea
                id="bio"
                value={formData.bio || ''}
                onChange={(e) => setFormData({ ...formData, bio: e.target.value })}
                rows={3}
                placeholder="Brief description (max 200 characters)"
                maxLength={200}
              />
            </div>

            <div className="space-y-2">
              <Label htmlFor="linkedin_url">LinkedIn URL</Label>
              <Input
                id="linkedin_url"
                type="url"
                value={formData.linkedin_url || ''}
                onChange={(e) => setFormData({ ...formData, linkedin_url: e.target.value })}
                placeholder="https://linkedin.com/in/username"
              />
            </div>

            <div className="space-y-2">
              <Label>Profile Photo</Label>
              <FileUploader
                type="profile"
                accept="image/*"
                currentFile={formData.profile_photo_url}
                onUploadComplete={(url) =>
                  setFormData({ ...formData, profile_photo_url: url })
                }
              />
            </div>

            <div className="flex items-center space-x-2">
              <Switch
                id="is_active"
                checked={formData.is_active}
                onCheckedChange={(checked) =>
                  setFormData({ ...formData, is_active: checked })
                }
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
                {submitting ? 'Saving...' : selectedMember ? 'Update' : 'Create'}
              </Button>
            </div>
          </form>
        </DialogContent>
      </Dialog>

      {/* Delete Confirmation */}
      <ConfirmDialog
        open={showDeleteDialog}
        onOpenChange={setShowDeleteDialog}
        title="Delete Team Member"
        description={`Are you sure you want to delete ${selectedMember?.full_name}? This action cannot be undone.`}
        onConfirm={confirmDelete}
        confirmText="Delete"
        variant="destructive"
      />
    </AdminLayout>
  )
}
