import api from './api'
import { Research, ResearchCreate, ResearchUpdate } from '../types/research.types'

export const researchService = {
  async getAll(params?: { is_active?: boolean; status?: string }): Promise<Research[]> {
    const response = await api.get<Research[]>('/research', { params })
    return response.data
  },

  async getById(id: string): Promise<Research> {
    const response = await api.get<Research>(`/admin/research/${id}`)
    return response.data
  },

  async create(data: ResearchCreate): Promise<Research> {
    const response = await api.post<Research>('/admin/research', data)
    return response.data
  },

  async update(id: string, data: ResearchUpdate): Promise<Research> {
    const response = await api.put<Research>(`/admin/research/${id}`, data)
    return response.data
  },

  async delete(id: string): Promise<void> {
    await api.delete(`/admin/research/${id}`)
  },

  async updateOrder(items: { id: string; display_order: number }[]): Promise<void> {
    await api.post('/admin/research/reorder', { items })
  },
}
