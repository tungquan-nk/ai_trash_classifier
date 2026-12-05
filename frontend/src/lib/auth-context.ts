import * as React from 'react'
import type { AuthUser } from '@/lib/api'

export const AUTH_TOKEN_STORAGE_KEY = 'ecosort_auth_token'

export interface AuthContextValue {
  user: AuthUser | null
  token: string | null
  isAuthenticated: boolean
  isLoading: boolean
  setSession: (token: string, user: AuthUser) => void
  clearSession: () => void
  refreshUser: () => Promise<void>
}

export const AuthContext = React.createContext<AuthContextValue | null>(null)

export function readStoredToken(): string | null {
  try {
    const token = window.localStorage.getItem(AUTH_TOKEN_STORAGE_KEY)
    return token && token.trim().length > 0 ? token.trim() : null
  } catch {
    return null
  }
}

export function writeStoredToken(token: string | null): void {
  try {
    if (token) {
      window.localStorage.setItem(AUTH_TOKEN_STORAGE_KEY, token)
    } else {
      window.localStorage.removeItem(AUTH_TOKEN_STORAGE_KEY)
    }
  } catch {
    // Ignore storage failures in restricted environments
  }
}

export function useAuth(): AuthContextValue {
  const ctx = React.useContext(AuthContext)
  if (!ctx) {
    throw new Error('useAuth must be used within an AuthProvider')
  }
  return ctx
}
