export interface Update {
  id: string
  title: string
  content: string
  priority: 'normal' | 'high' | 'urgent'
  is_active: boolean
  start_date: string
  end_date?: string
  display_order: number
  created_at: string
  updated_at: string
  created_by: string
}

export interface UpdateCreate {
  title: string
  content: string
  priority?: 'normal' | 'high' | 'urgent'
  is_active?: boolean
  start_date: string
  end_date?: string
  display_order?: number
}

export interface UpdateUpdate extends Partial<UpdateCreate> {}
