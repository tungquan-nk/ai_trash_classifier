import { CheckCircle2, Leaf, UserRound } from 'lucide-react'
import { Link, NavLink } from 'react-router-dom'
import { useAuth } from '@/lib/auth-context'
import { cn } from '@/lib/utils'
import { NAV_ITEMS } from './nav-items'

export function TopNavbar() {
  const { user, isAuthenticated, isLoading } = useAuth()
  const displayName = user?.full_name?.trim() || user?.email || 'Đã đăng nhập'

  return (
    <header className="sticky top-0 z-40 border-b border-border bg-card/90 backdrop-blur-md">
      {/* Desktop Navbar */}
      <div className="mx-auto hidden h-16 max-w-[1200px] items-center justify-between gap-6 px-6 md:flex">
        <Link
          to="/"
          className="flex items-center gap-2.5 rounded-xl py-1 pr-2 focus-visible:outline-none focus-visible:ring-3 focus-visible:ring-ring/50"
        >
          <span
            className="flex size-9 items-center justify-center rounded-xl bg-primary text-primary-foreground shadow-xs"
            aria-hidden="true"
          >
            <Leaf className="size-5" />
          </span>
          <span className="text-lg font-extrabold tracking-tight text-foreground">
            EcoSort <span className="text-primary-dark">AI</span>
          </span>
        </Link>

        <nav aria-label="Điều hướng chính" className="flex items-center gap-1.5">
          {NAV_ITEMS.map(({ to, label, icon: Icon, end }) => (
            <NavLink
              key={to}
              to={to}
              end={end}
              className={({ isActive }) =>
                cn(
                  'inline-flex h-11 items-center gap-2 rounded-xl px-4 text-sm font-semibold transition-colors focus-visible:outline-none focus-visible:ring-3 focus-visible:ring-ring/50',
                  isActive
                    ? 'bg-primary-light text-primary-dark'
                    : 'text-muted-foreground hover:bg-muted hover:text-foreground',
                )
              }
            >
              <Icon className="size-4 shrink-0" aria-hidden="true" />
              <span>{label}</span>
            </NavLink>
          ))}
        </nav>

        <Link
          to="/account"
          className={cn(
            'inline-flex h-10 max-w-52 items-center gap-2 rounded-full border px-3.5 text-xs font-semibold transition-colors focus-visible:outline-none focus-visible:ring-3 focus-visible:ring-ring/50',
            isAuthenticated
              ? 'border-primary/35 bg-primary-light text-primary-dark hover:bg-primary/15'
              : 'border-warning/35 bg-warning-light text-warning-foreground hover:bg-warning/15',
          )}
        >
          {isAuthenticated ? (
            <CheckCircle2 className="size-3.5 shrink-0" aria-hidden="true" />
          ) : (
            <UserRound className="size-3.5 shrink-0" aria-hidden="true" />
          )}
          <span className="truncate">
            {isLoading ? 'Đang kiểm tra...' : isAuthenticated ? displayName : 'Chế độ Khách'}
          </span>
        </Link>
      </div>

      {/* Mobile Compact Header */}
      <div className="flex h-14 items-center justify-between px-4 md:hidden">
        <Link
          to="/"
          className="flex min-h-11 items-center gap-2 rounded-xl py-1 pr-1 focus-visible:outline-none focus-visible:ring-3 focus-visible:ring-ring/50"
        >
          <span
            className="flex size-8 items-center justify-center rounded-lg bg-primary text-primary-foreground shadow-xs"
            aria-hidden="true"
          >
            <Leaf className="size-4" />
          </span>
          <span className="text-base font-extrabold tracking-tight text-foreground">
            EcoSort <span className="text-primary-dark">AI</span>
          </span>
        </Link>

        <Link
          to="/account"
          className={cn(
            'inline-flex h-11 max-w-40 items-center gap-1.5 rounded-full border px-3 text-xs font-semibold focus-visible:outline-none focus-visible:ring-3 focus-visible:ring-ring/50',
            isAuthenticated
              ? 'border-primary/35 bg-primary-light text-primary-dark'
              : 'border-warning/35 bg-warning-light text-warning-foreground',
          )}
        >
          {isAuthenticated ? (
            <CheckCircle2 className="size-3.5 shrink-0" aria-hidden="true" />
          ) : (
            <UserRound className="size-3.5 shrink-0" aria-hidden="true" />
          )}
          <span className="truncate">
            {isLoading ? '...' : isAuthenticated ? displayName : 'Khách'}
          </span>
        </Link>
      </div>
    </header>
  )
}
