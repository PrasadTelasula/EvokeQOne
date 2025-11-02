import api from './api'
import { AuditLog, AuditLogFilters } from '../types/audit.types'
import { PaginatedResponse } from '../types/api.types'

export const auditService = {
  async getAll(filters?: AuditLogFilters): Promise<PaginatedResponse<AuditLog>> {
    const response = await api.get<PaginatedResponse<AuditLog>>('/admin/audit-logs', {
      params: filters,
    })
    return response.data
  },

  async exportToCsv(filters?: AuditLogFilters): Promise<Blob> {
    const response = await api.get('/admin/audit-logs/export', {
      params: filters,
      responseType: 'blob',
    })
    return response.data
  },
}
