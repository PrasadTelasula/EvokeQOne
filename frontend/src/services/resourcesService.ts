import api from './api'
import { Resource, ResourceCreate, ResourceUpdate } from '../types/resources.types'

export const resourcesService = {
  async getAll(params?: {
    is_active?: boolean
    resource_type?: string
    tags?: string[]
  }): Promise<Resource[]> {
    const response = await api.get<Resource[]>('/resources', { params })
    return response.data
  },

  async getById(id: string): Promise<Resource> {
    const response = await api.get<Resource>(`/admin/resources/${id}`)
    return response.data
  },

  async create(data: ResourceCreate): Promise<Resource> {
    const response = await api.post<Resource>('/admin/resources', data)
    return response.data
  },

  async update(id: string, data: ResourceUpdate): Promise<Resource> {
    const response = await api.put<Resource>(`/admin/resources/${id}`, data)
    return response.data
  },

  async delete(id: string): Promise<void> {
    await api.delete(`/admin/resources/${id}`)
  },

  async updateOrder(items: { id: string; display_order: number }[]): Promise<void> {
    await api.post('/admin/resources/reorder', { items })
  },
}
