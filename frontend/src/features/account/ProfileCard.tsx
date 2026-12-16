import { BarChart3, Calendar, CheckCircle2, LogOut, Mail, ScanLine } from 'lucide-react'
import { Link } from 'react-router-dom'
import { Badge } from '@/components/ui/badge'
import { Button, buttonVariants } from '@/components/ui/button'
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from '@/components/ui/card'
import type { AuthUser } from '@/lib/api'
import { cn } from '@/lib/utils'

interface ProfileCardProps {
  user: AuthUser
  onLogout: () => void
}

const dateFormatter = new Intl.DateTimeFormat('vi-VN', {
  day: '2-digit',
  month: '2-digit',
  year: 'numeric',
})

function getInitials(fullName: string, email: string): string {
  const parts = fullName.trim().split(/\s+/).filter(Boolean)
  if (parts.length >= 2) {
    return `${parts[0][0]}${parts[parts.length - 1][0]}`.toUpperCase()
  }
  if (parts.length === 1) {
    return parts[0].slice(0, 2).toUpperCase()
  }
  return email.slice(0, 2).toUpperCase()
}

function formatJoinDate(isoString: string): string {
  const date = new Date(isoString)
  if (Number.isNaN(date.getTime())) return '—'
  return dateFormatter.format(date)
}

export function ProfileCard({ user, onLogout }: ProfileCardProps) {
  const displayName = user.full_name.trim() || 'Người dùng EcoSort'
  const initials = getInitials(user.full_name, user.email)
  const joinDate = formatJoinDate(user.created_at)

  return (
    <Card>
      <CardHeader className="pb-4">
        <div className="flex min-w-0 flex-wrap items-start justify-between gap-3">
          <div className="flex min-w-0 flex-1 items-center gap-3.5">
            <span
              aria-hidden="true"
              className="flex size-12 shrink-0 items-center justify-center rounded-2xl bg-primary-light text-base font-extrabold text-primary-dark"
            >
              {initials}
            </span>
            <div className="min-w-0 flex-1 space-y-0.5">
              <CardTitle className="truncate text-lg font-bold">{displayName}</CardTitle>
              <CardDescription className="truncate text-xs sm:text-sm">
                {user.email}
              </CardDescription>
            </div>
          </div>

          <Badge className="shrink-0 bg-primary-light text-primary-dark">
            <CheckCircle2 className="size-3.5" aria-hidden="true" />
            <span>Đã đăng nhập</span>
          </Badge>
        </div>
      </CardHeader>

      <CardContent className="space-y-5">
        <dl className="space-y-3 rounded-xl border border-border bg-muted/30 p-4 text-sm">
          <div className="flex items-center justify-between gap-3">
            <dt className="flex items-center gap-2 text-xs font-medium text-muted-foreground">
              <Mail className="size-3.5 shrink-0" aria-hidden="true" />
              <span>Email</span>
            </dt>
            <dd className="min-w-0 truncate font-semibold text-foreground" title={user.email}>
              {user.email}
            </dd>
          </div>

          <div className="flex items-center justify-between gap-3 border-t border-border/70 pt-3">
            <dt className="flex items-center gap-2 text-xs font-medium text-muted-foreground">
              <Calendar className="size-3.5 shrink-0" aria-hidden="true" />
              <span>Ngày tham gia</span>
            </dt>
            <dd className="font-semibold text-foreground">{joinDate}</dd>
          </div>
        </dl>

        <p className="rounded-xl border border-primary/25 bg-primary-light/40 px-3.5 py-2.5 text-xs leading-relaxed text-primary-dark">
          Lịch sử phân loại và giỏ ve chai được lưu riêng theo tài khoản này, tách biệt với bộ nhớ tạm của Chế độ Khách.
        </p>

        <div className="grid grid-cols-1 gap-2.5 sm:grid-cols-2">
          <Link
            to="/"
            className={cn(buttonVariants({ variant: 'default', size: 'default' }), 'w-full')}
          >
            <ScanLine className="size-4" aria-hidden="true" />
            <span>Quét rác ngay</span>
          </Link>
          <Link
            to="/management"
            className={cn(buttonVariants({ variant: 'outline', size: 'default' }), 'w-full')}
          >
            <BarChart3 className="size-4" aria-hidden="true" />
            <span>Mở trang Quản lý</span>
          </Link>
        </div>

        <Button
          type="button"
          variant="outline"
          onClick={onLogout}
          className="w-full border-destructive/35 text-destructive hover:bg-destructive/10 hover:text-destructive"
        >
          <LogOut className="size-4" aria-hidden="true" />
          <span>Đăng xuất</span>
        </Button>
      </CardContent>
    </Card>
  )
}
