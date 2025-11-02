import { type FC, useEffect, useState } from 'react'
import { AdminLayout } from '../../components/layout/AdminLayout'
import { Button } from '../../components/ui/button'
import { Download, Filter } from 'lucide-react'
import { DataTable, Column } from '../../components/admin/DataTable'
import { LoadingSpinner } from '../../components/shared/LoadingSpinner'
import { ErrorMessage } from '../../components/shared/ErrorMessage'
import { Input } from '../../components/ui/input'
import { Label } from '../../components/ui/label'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '../../components/ui/select'
import { auditService } from '../../services/auditService'
import { AuditLog, AuditLogFilters } from '../../types/audit.types'
import { formatDateTime } from '../../utils/formatters'
import { AUDIT_ACTIONS } from '../../utils/constants'
import { useToast } from '../../components/ui/use-toast'

export const AuditLogs: FC = () => {
  const [logs, setLogs] = useState<AuditLog[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [filters, setFilters] = useState<AuditLogFilters>({
    page: 1,
    limit: 20,
  })
  const [totalPages, setTotalPages] = useState(1)
  const { toast } = useToast()

  const fetchLogs = async () => {
    setLoading(true)
    try {
      const response = await auditService.getAll(filters)
      setLogs(response.items)
      setTotalPages(response.pages)
      setError(null)
    } catch (err: any) {
      setError(err.response?.data?.message || 'Failed to load audit logs')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchLogs()
  }, [filters])

  const handleExport = async () => {
    try {
      const blob = await auditService.exportToCsv(filters)
      const url = window.URL.createObjectURL(blob)
      const a = document.createElement('a')
      a.href = url
      a.download = `audit-logs-${new Date().toISOString().split('T')[0]}.csv`
      document.body.appendChild(a)
      a.click()
      window.URL.revokeObjectURL(url)
      document.body.removeChild(a)
      toast({ title: 'Success', description: 'Audit logs exported successfully' })
    } catch (err: any) {
      toast({
        title: 'Error',
        description: err.response?.data?.message || 'Export failed',
        variant: 'destructive',
      })
    }
  }

  const columns: Column<AuditLog>[] = [
    {
      key: 'created_at',
      label: 'Timestamp',
      render: (log) => formatDateTime(log.created_at),
    },
    {
      key: 'action',
      label: 'Action',
      render: (log) => (
        <span className={`font-medium ${AUDIT_ACTIONS[log.action]?.color || 'text-gray-600'}`}>
          {AUDIT_ACTIONS[log.action]?.label || log.action}
        </span>
      ),
    },
    {
      key: 'entity_type',
      label: 'Entity',
      render: (log) => (
        <span className="capitalize">{log.entity_type.replace('_', ' ')}</span>
      ),
    },
    {
      key: 'user_id',
      label: 'User ID',
      render: (log) => <span className="font-mono text-xs">{log.user_id.substring(0, 8)}...</span>,
    },
    { key: 'ip_address', label: 'IP Address' },
    {
      key: 'details',
      label: 'Details',
      render: (log) => (
        <button
          onClick={() => {
            // Show details in a dialog or modal
            console.log('Old:', log.old_values, 'New:', log.new_values)
          }}
          className="text-blue-600 hover:underline text-sm"
        >
          View
        </button>
      ),
    },
  ]

  return (
    <AdminLayout>
      <div className="space-y-6">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold text-gray-900">Audit Logs</h1>
            <p className="text-gray-500 mt-2">Track all system activities and changes</p>
          </div>
          <Button onClick={handleExport}>
            <Download className="w-4 h-4 mr-2" />
            Export CSV
          </Button>
        </div>

        {/* Filters */}
        <div className="bg-white p-6 rounded-lg border border-gray-200 space-y-4">
          <div className="flex items-center gap-2">
            <Filter className="w-5 h-5 text-gray-500" />
            <h2 className="font-semibold text-gray-900">Filters</h2>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="space-y-2">
              <Label htmlFor="action">Action</Label>
              <Select
                value={filters.action || 'all'}
                onValueChange={(value) =>
                  setFilters({
                    ...filters,
                    action: value === 'all' ? undefined : value,
                    page: 1,
                  })
                }
              >
                <SelectTrigger>
                  <SelectValue />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="all">All Actions</SelectItem>
                  <SelectItem value="create">Create</SelectItem>
                  <SelectItem value="update">Update</SelectItem>
                  <SelectItem value="delete">Delete</SelectItem>
                  <SelectItem value="login">Login</SelectItem>
                  <SelectItem value="logout">Logout</SelectItem>
                </SelectContent>
              </Select>
            </div>

            <div className="space-y-2">
              <Label htmlFor="entity_type">Entity Type</Label>
              <Select
                value={filters.entity_type || 'all'}
                onValueChange={(value) =>
                  setFilters({
                    ...filters,
                    entity_type: value === 'all' ? undefined : value,
                    page: 1,
                  })
                }
              >
                <SelectTrigger>
                  <SelectValue />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="all">All Types</SelectItem>
                  <SelectItem value="team_member">Team Member</SelectItem>
                  <SelectItem value="update">Update</SelectItem>
                  <SelectItem value="tool">Tool</SelectItem>
                  <SelectItem value="resource">Resource</SelectItem>
                  <SelectItem value="research">Research</SelectItem>
                  <SelectItem value="user">User</SelectItem>
                </SelectContent>
              </Select>
            </div>

            <div className="space-y-2">
              <Label htmlFor="start_date">Start Date</Label>
              <Input
                id="start_date"
                type="date"
                value={filters.start_date || ''}
                onChange={(e) =>
                  setFilters({ ...filters, start_date: e.target.value, page: 1 })
                }
              />
            </div>

            <div className="space-y-2">
              <Label htmlFor="end_date">End Date</Label>
              <Input
                id="end_date"
                type="date"
                value={filters.end_date || ''}
                onChange={(e) =>
                  setFilters({ ...filters, end_date: e.target.value, page: 1 })
                }
              />
            </div>
          </div>

          <div className="flex justify-end">
            <Button
              variant="outline"
              onClick={() => {
                setFilters({ page: 1, limit: 20 })
              }}
            >
              Clear Filters
            </Button>
          </div>
        </div>

        {loading ? (
          <LoadingSpinner size="lg" />
        ) : error ? (
          <ErrorMessage message={error} />
        ) : (
          <>
            <DataTable
              columns={columns}
              data={logs}
              keyExtractor={(log) => log.id}
              emptyMessage="No audit logs found for the selected filters."
            />

            {/* Pagination */}
            {totalPages > 1 && (
              <div className="flex items-center justify-center gap-2">
                <Button
                  variant="outline"
                  onClick={() =>
                    setFilters({ ...filters, page: Math.max(1, (filters.page || 1) - 1) })
                  }
                  disabled={(filters.page || 1) <= 1}
                >
                  Previous
                </Button>
                <span className="text-sm text-gray-600">
                  Page {filters.page || 1} of {totalPages}
                </span>
                <Button
                  variant="outline"
                  onClick={() =>
                    setFilters({ ...filters, page: Math.min(totalPages, (filters.page || 1) + 1) })
                  }
                  disabled={(filters.page || 1) >= totalPages}
                >
                  Next
                </Button>
              </div>
            )}
          </>
        )}
      </div>
    </AdminLayout>
  )
}
