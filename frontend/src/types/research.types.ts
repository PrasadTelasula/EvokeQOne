export interface Research {
  id: string
  title: string
  description: string
  status: 'ongoing' | 'completed' | 'planned'
  lead_researcher: string
  tags: string[]
  document_url?: string
  is_active: boolean
  display_order: number
  created_at: string
  updated_at: string
  created_by: string
}

export interface ResearchCreate {
  title: string
  description: string
  status: 'ongoing' | 'completed' | 'planned'
  lead_researcher: string
  tags?: string[]
  document_url?: string
  is_active?: boolean
  display_order?: number
}

export interface ResearchUpdate extends Partial<ResearchCreate> {}
