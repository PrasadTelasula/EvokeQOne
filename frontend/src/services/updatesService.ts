import api from './api'
import { Update, UpdateCreate, UpdateUpdate } from '../types/updates.types'

export const updatesService = {
  async getAll(params?: { is_active?: boolean }): Promise<Update[]> {
    const response = await api.get<Update[]>('/updates', { params })
    return response.data
  },

  async getById(id: string): Promise<Update> {
    const response = await api.get<Update>(`/admin/updates/${id}`)
    return response.data
  },

  async create(data: UpdateCreate): Promise<Update> {
    const response = await api.post<Update>('/admin/updates', data)
    return response.data
  },

  async update(id: string, data: UpdateUpdate): Promise<Update> {
    const response = await api.put<Update>(`/admin/updates/${id}`, data)
    return response.data
  },

  async delete(id: string): Promise<void> {
    await api.delete(`/admin/updates/${id}`)
  },

  async updateOrder(items: { id: string; display_order: number }[]): Promise<void> {
    await api.post('/admin/updates/reorder', { items })
  },
}
