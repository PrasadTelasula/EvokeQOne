export interface Tool {
  id: string
  name: string
  category: 'automation' | 'performance' | 'security'
  description: string
  icon_url?: string
  download_url: string
  version?: string
  is_active: boolean
  display_order: number
  created_at: string
  updated_at: string
  created_by: string
}

export interface ToolCreate {
  name: string
  category: 'automation' | 'performance' | 'security'
  description: string
  icon_url?: string
  download_url: string
  version?: string
  is_active?: boolean
  display_order?: number
}

export interface ToolUpdate extends Partial<ToolCreate> {}
