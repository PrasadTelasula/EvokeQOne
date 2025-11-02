export interface AuditLog {
  id: string
  user_id: string
  action: 'create' | 'update' | 'delete' | 'login' | 'logout'
  entity_type: 'team_member' | 'update' | 'tool' | 'resource' | 'research' | 'user'
  entity_id?: string
  old_values?: Record<string, any>
  new_values?: Record<string, any>
  ip_address: string
  user_agent: string
  created_at: string
}

export interface AuditLogFilters {
  user_id?: string
  action?: string
  entity_type?: string
  start_date?: string
  end_date?: string
  page?: number
  limit?: number
}
