import { ArrowRight, Lock, ScanLine } from 'lucide-react'
import { Link } from 'react-router-dom'
import { buttonVariants } from '@/components/ui/button'
import { Card, CardContent } from '@/components/ui/card'
import { cn } from '@/lib/utils'

export function GuestGateCard() {
  return (
    <Card className="bg-primary-light/40 ring-primary/25">
      <CardContent className="flex flex-col items-start justify-between gap-5 py-6 sm:flex-row sm:items-center">
        <div className="flex items-start gap-3.5">
          <span
            className="flex size-11 shrink-0 items-center justify-center rounded-xl bg-primary text-primary-foreground shadow-xs"
            aria-hidden="true"
          >
            <Lock className="size-5" />
          </span>
          <div className="space-y-1.5">
            <h2 className="text-base font-bold text-foreground sm:text-lg">
              Đăng nhập để quản lý lịch sử & giỏ ve chai
            </h2>
            <p className="max-w-xl text-sm leading-relaxed text-muted-foreground">
              Theo dõi tổng tiền tiết kiệm, thống kê giỏ ve chai theo từng loại rác và quản lý toàn bộ lịch sử phân loại theo tài khoản cá nhân. Phiên quét tạm ở Chế độ Khách sẽ không tự đồng bộ khi đăng nhập.
            </p>
          </div>
        </div>

        <div className="flex w-full flex-col gap-2 sm:w-auto sm:shrink-0 sm:flex-row">
          <Link
            to="/account"
            className={cn(buttonVariants({ variant: 'default' }), 'w-full sm:w-auto')}
          >
            <span>Đăng nhập / Đăng ký</span>
            <ArrowRight className="size-4" aria-hidden="true" />
          </Link>
          <Link
            to="/"
            className={cn(buttonVariants({ variant: 'outline' }), 'w-full bg-card sm:w-auto')}
          >
            <ScanLine className="size-4" aria-hidden="true" />
            <span>Quét rác ngay</span>
          </Link>
        </div>
      </CardContent>
    </Card>
  )
}
