export interface TeamMember {
  id: string
  full_name: string
  role_title: string
  profile_photo_url?: string
  bio?: string
  email?: string
  linkedin_url?: string
  display_order: number
  is_active: boolean
  created_at: string
  updated_at: string
}

export interface TeamMemberCreate {
  full_name: string
  role_title: string
  bio?: string
  email?: string
  linkedin_url?: string
  display_order?: number
}

export interface TeamMemberUpdate extends Partial<TeamMemberCreate> {
  is_active?: boolean
}
