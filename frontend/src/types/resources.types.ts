export interface Resource {
  id: string
  title: string
  description: string
  resource_type: 'presentation' | 'video' | 'document' | 'link'
  file_url: string
  thumbnail_url?: string
  tags: string[]
  is_active: boolean
  display_order: number
  created_at: string
  updated_at: string
  created_by: string
}

export interface ResourceCreate {
  title: string
  description: string
  resource_type: 'presentation' | 'video' | 'document' | 'link'
  file_url: string
  thumbnail_url?: string
  tags?: string[]
  is_active?: boolean
  display_order?: number
}

export interface ResourceUpdate extends Partial<ResourceCreate> {}
