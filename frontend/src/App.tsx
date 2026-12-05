import * as React from 'react'
import { BrowserRouter, Navigate, Route, Routes } from 'react-router-dom'
import { AppLayout } from '@/components/layout/AppLayout'
import { AuthProvider } from '@/lib/auth'
import { HomePage } from '@/pages/HomePage'

const ManagementPage = React.lazy(() =>
  import('@/pages/ManagementPage').then((mod) => ({ default: mod.ManagementPage })),
)
const AccountPage = React.lazy(() =>
  import('@/pages/AccountPage').then((mod) => ({ default: mod.AccountPage })),
)

function RouteLoadingFallback() {
  return (
    <div
      role="status"
      aria-busy="true"
      aria-label="Đang tải trang"
      className="space-y-4 py-4"
    >
      <div className="h-8 w-56 animate-pulse rounded-lg bg-muted" />
      <div className="h-44 w-full animate-pulse rounded-2xl bg-muted" />
    </div>
  )
}

export function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <Routes>
          <Route element={<AppLayout />}>
            <Route index element={<HomePage />} />
            <Route
              path="management"
              element={
                <React.Suspense fallback={<RouteLoadingFallback />}>
                  <ManagementPage />
                </React.Suspense>
              }
            />
            <Route
              path="account"
              element={
                <React.Suspense fallback={<RouteLoadingFallback />}>
                  <AccountPage />
                </React.Suspense>
              }
            />
            <Route path="*" element={<Navigate to="/" replace />} />
          </Route>
        </Routes>
      </BrowserRouter>
    </AuthProvider>
  )
}

export default App
