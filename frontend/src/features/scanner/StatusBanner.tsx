import { ArrowRight, CheckCircle2, Info } from 'lucide-react'
import { Link } from 'react-router-dom'
import { Badge } from '@/components/ui/badge'
import { buttonVariants } from '@/components/ui/button'
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from '@/components/ui/card'
import { useAuth } from '@/lib/auth-context'
import { cn } from '@/lib/utils'

export function StatusBanner() {
  const { user, isAuthenticated, isLoading } = useAuth()

  if (isLoading) {
    return (
      <Card aria-busy="true" aria-label="Đang kiểm tra trạng thái đăng nhập">
        <CardContent className="space-y-3 py-5">
          <div className="h-5 w-44 animate-pulse rounded-md bg-muted" />
          <div className="h-4 w-full animate-pulse rounded-md bg-muted" />
          <div className="h-11 w-48 animate-pulse rounded-xl bg-muted" />
        </CardContent>
      </Card>
    )
  }

  if (isAuthenticated && user) {
    const displayName = user.full_name.trim() || user.email
    return (
      <Card className="bg-primary-light/50 ring-primary/30">
        <CardHeader className="pb-3">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <CardTitle className="flex items-center gap-2 text-base font-bold text-primary-dark">
              <CheckCircle2 className="size-4 shrink-0" aria-hidden="true" />
              <span>Đã đăng nhập</span>
            </CardTitle>
            <Badge className="bg-primary text-primary-foreground">
              Lưu tài khoản
            </Badge>
          </div>
          <CardDescription className="text-foreground/80">
            Xin chào <strong className="font-semibold text-foreground">{displayName}</strong>. Mọi phiên lưu mới sẽ được ghi nhận vào lịch sử và giỏ ve chai của bạn.
          </CardDescription>
        </CardHeader>
        <CardContent>
          <Link
            to="/management"
            className={cn(
              buttonVariants({ variant: 'outline', size: 'default' }),
              'border-primary/35 bg-card text-primary-dark hover:bg-primary-light',
            )}
          >
            <span>Mở trang Quản lý</span>
            <ArrowRight className="size-4" aria-hidden="true" />
          </Link>
        </CardContent>
      </Card>
    )
  }

  return (
    <Card className="bg-warning-light/60 ring-warning/30">
      <CardHeader className="pb-3">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <CardTitle className="flex items-center gap-2 text-base font-bold text-warning-foreground">
            <Info className="size-4 shrink-0" aria-hidden="true" />
            <span>Chế độ Khách</span>
          </CardTitle>
          <Badge
            variant="outline"
            className="border-warning/40 bg-card text-warning-foreground"
          >
            Lưu tạm 1 phiên
          </Badge>
        </div>
        <CardDescription className="text-warning-foreground/90">
          Quét rác ngay không cần đăng nhập. Trình duyệt chỉ giữ 1 phiên lưu gần nhất (tự ghi đè) và không đồng bộ khi đăng nhập.
        </CardDescription>
      </CardHeader>
      <CardContent>
        <Link
          to="/account"
          className={cn(
            buttonVariants({ variant: 'outline', size: 'default' }),
            'border-warning/40 bg-card text-warning-foreground hover:bg-warning/10',
          )}
        >
          <span>Đăng nhập để lưu dài hạn</span>
          <ArrowRight className="size-4" aria-hidden="true" />
        </Link>
      </CardContent>
    </Card>
  )
}
