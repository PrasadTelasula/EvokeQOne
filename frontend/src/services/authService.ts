import api from './api'
import { LoginCredentials, LoginResponse, User } from '../types/auth.types'

export const authService = {
  async login(credentials: LoginCredentials): Promise<LoginResponse> {
    const response = await api.post<LoginResponse>('/auth/login/', credentials)
    return response.data
  },

  async logout(): Promise<void> {
    await api.post('/auth/logout/')
  },

  async refreshToken(refreshToken: string): Promise<{ access_token: string }> {
    const response = await api.post('/auth/refresh/', { refresh_token: refreshToken })
    return response.data
  },

  async getCurrentUser(): Promise<User> {
    const response = await api.get<User>('/auth/me/')
    return response.data
  },

  async requestPasswordReset(email: string): Promise<void> {
    await api.post('/auth/password-reset', { email })
  },

  async resetPassword(token: string, newPassword: string): Promise<void> {
    await api.post('/auth/password-reset/confirm', {
      token,
      new_password: newPassword,
    })
  },
}
