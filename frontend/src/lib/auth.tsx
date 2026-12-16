import * as React from 'react'
import { ApiError, getCurrentUser, type AuthUser } from '@/lib/api'
import {
  AUTH_TOKEN_STORAGE_KEY,
  AuthContext,
  readStoredToken,
  writeStoredToken,
  type AuthContextValue,
} from '@/lib/auth-context'

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [token, setToken] = React.useState<string | null>(() => readStoredToken())
  const [user, setUser] = React.useState<AuthUser | null>(null)
  const [resolvedToken, setResolvedToken] = React.useState<string | null>(null)
  const syncedTokenRef = React.useRef<string | null>(null)
  const abortRef = React.useRef<AbortController | null>(null)

  const clearSession = React.useCallback(() => {
    abortRef.current?.abort()
    syncedTokenRef.current = null
    writeStoredToken(null)
    setToken(null)
    setUser(null)
    setResolvedToken(null)
  }, [])

  const setSession = React.useCallback((nextToken: string, nextUser: AuthUser) => {
    abortRef.current?.abort()
    syncedTokenRef.current = nextToken
    writeStoredToken(nextToken)
    setToken(nextToken)
    setUser(nextUser)
    setResolvedToken(nextToken)
  }, [])

  const loadProfile = React.useCallback(async (activeToken: string) => {
    abortRef.current?.abort()
    const controller = new AbortController()
    abortRef.current = controller
    try {
      const profile = await getCurrentUser(activeToken, controller.signal)
      if (!controller.signal.aborted) {
        setUser(profile)
        setResolvedToken(activeToken)
      }
    } catch (error) {
      if (controller.signal.aborted) return
      if (error instanceof ApiError && error.status === 401) {
        syncedTokenRef.current = null
        writeStoredToken(null)
        setToken(null)
        setUser(null)
        setResolvedToken(null)
      } else {
        setUser(null)
        setResolvedToken(activeToken)
      }
    }
  }, [])

  React.useEffect(() => {
    if (!token) {
      syncedTokenRef.current = null
      return
    }
    if (syncedTokenRef.current === token) {
      return
    }
    syncedTokenRef.current = token
    void loadProfile(token)
    return () => {
      abortRef.current?.abort()
      syncedTokenRef.current = null
    }
  }, [token, loadProfile])

  React.useEffect(() => {
    const onStorage = (event: StorageEvent) => {
      if (event.key !== AUTH_TOKEN_STORAGE_KEY) return
      abortRef.current?.abort()
      syncedTokenRef.current = null
      const nextToken = readStoredToken()
      setToken(nextToken)
      setUser(null)
      setResolvedToken(null)
    }
    window.addEventListener('storage', onStorage)
    return () => window.removeEventListener('storage', onStorage)
  }, [])

  const refreshUser = React.useCallback(async () => {
    const activeToken = readStoredToken()
    if (!activeToken) {
      clearSession()
      return
    }
    syncedTokenRef.current = activeToken
    setToken(activeToken)
    setResolvedToken(null)
    await loadProfile(activeToken)
  }, [clearSession, loadProfile])

  const isLoading = Boolean(token && resolvedToken !== token)
  const activeUser = token && resolvedToken === token ? user : null

  const value = React.useMemo<AuthContextValue>(
    () => ({
      user: activeUser,
      token: activeUser ? token : null,
      isAuthenticated: Boolean(activeUser && token),
      isLoading,
      setSession,
      clearSession,
      refreshUser,
    }),
    [activeUser, token, isLoading, setSession, clearSession, refreshUser],
  )

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}
