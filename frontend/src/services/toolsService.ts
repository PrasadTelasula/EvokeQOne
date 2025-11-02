import api from './api'
import { Tool, ToolCreate, ToolUpdate } from '../types/tools.types'

export const toolsService = {
  async getAll(params?: { is_active?: boolean; category?: string }): Promise<Tool[]> {
    const response = await api.get<Tool[]>('/tools', { params })
    return response.data
  },

  async getById(id: string): Promise<Tool> {
    const response = await api.get<Tool>(`/admin/tools/${id}`)
    return response.data
  },

  async create(data: ToolCreate): Promise<Tool> {
    const response = await api.post<Tool>('/admin/tools', data)
    return response.data
  },

  async update(id: string, data: ToolUpdate): Promise<Tool> {
    const response = await api.put<Tool>(`/admin/tools/${id}`, data)
    return response.data
  },

  async delete(id: string): Promise<void> {
    await api.delete(`/admin/tools/${id}`)
  },

  async updateOrder(items: { id: string; display_order: number }[]): Promise<void> {
    await api.post('/admin/tools/reorder', { items })
  },
}
