import api from './api'
import { TeamMember, TeamMemberCreate, TeamMemberUpdate } from '../types/team.types'
import { PaginatedResponse } from '../types/api.types'

export const teamService = {
  async getAll(params?: { is_active?: boolean }): Promise<TeamMember[]> {
    const response = await api.get<TeamMember[]>('/team-members', { params })
    return response.data
  },

  async getById(id: string): Promise<TeamMember> {
    const response = await api.get<TeamMember>(`/admin/team-members/${id}`)
    return response.data
  },

  async create(data: TeamMemberCreate): Promise<TeamMember> {
    const response = await api.post<TeamMember>('/admin/team-members', data)
    return response.data
  },

  async update(id: string, data: TeamMemberUpdate): Promise<TeamMember> {
    const response = await api.put<TeamMember>(`/admin/team-members/${id}`, data)
    return response.data
  },

  async delete(id: string): Promise<void> {
    await api.delete(`/admin/team-members/${id}`)
  },

  async updateOrder(items: { id: string; display_order: number }[]): Promise<void> {
    await api.post('/admin/team-members/reorder', { items })
  },
}
