export const APP_NAME = import.meta.env.VITE_APP_NAME || 'Evoke Q One'
export const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1'
export const MAX_FILE_SIZE = parseInt(import.meta.env.VITE_FILE_UPLOAD_MAX_SIZE || '52428800')

export const ALLOWED_FILE_TYPES = {
  images: ['image/jpeg', 'image/png', 'image/svg+xml'],
  documents: ['application/pdf', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'],
  presentations: ['application/vnd.openxmlformats-officedocument.presentationml.presentation'],
  videos: ['video/mp4'],
}

export const TOOL_CATEGORIES = ['automation', 'performance', 'security'] as const
export const RESOURCE_TYPES = ['presentation', 'video', 'document', 'link'] as const
export const RESEARCH_STATUS = ['ongoing', 'completed', 'planned'] as const
export const UPDATE_PRIORITY = ['normal', 'high', 'urgent'] as const
export const USER_ROLES = ['admin', 'lead', 'member'] as const

export const ROUTES = {
  HOME: '/',
  LOGIN: '/login',
  ADMIN_DASHBOARD: '/admin/dashboard',
  ADMIN_TEAM: '/admin/team',
  ADMIN_UPDATES: '/admin/updates',
  ADMIN_TOOLS: '/admin/tools',
  ADMIN_RESOURCES: '/admin/resources',
  ADMIN_RESEARCH: '/admin/research',
  ADMIN_USERS: '/admin/users',
  ADMIN_AUDIT: '/admin/audit',
} as const
