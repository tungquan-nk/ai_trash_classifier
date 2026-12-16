import { Outlet } from 'react-router-dom'
import { Toaster } from '@/components/ui/sonner'
import { BottomDock } from './BottomDock'
import { TopNavbar } from './TopNavbar'

export function AppLayout() {
  return (
    <div className="flex min-h-dvh flex-col bg-background text-foreground">
      <a
        href="#main-content"
        className="sr-only focus:not-sr-only focus:fixed focus:top-3 focus:left-3 focus:z-50 focus:rounded-xl focus:bg-primary focus:px-4 focus:py-2.5 focus:text-sm focus:font-semibold focus:text-primary-foreground focus:shadow-md"
      >
        Chuyển đến nội dung chính
      </a>

      <TopNavbar />

      <main
        id="main-content"
        className="mx-auto w-full max-w-[1200px] flex-1 px-4 pt-6 pb-28 sm:px-6 md:pt-8 md:pb-12"
      >
        <Outlet />
      </main>

      <BottomDock />
      <Toaster position="top-right" richColors closeButton />
    </div>
  )
}
