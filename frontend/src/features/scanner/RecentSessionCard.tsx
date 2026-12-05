import { ArrowRight, Clock, Recycle, ScanLine, Trash2 } from 'lucide-react'
import { Link } from 'react-router-dom'
import { Badge } from '@/components/ui/badge'
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from '@/components/ui/card'
import type { HistoryItem } from '@/lib/api'
import type { GuestSessionRecord } from '@/lib/guestCache'
import { cn } from '@/lib/utils'
import {
  formatConfidencePercent,
  formatQuantity,
  formatVnd,
  WASTE_CATALOG,
} from '@/lib/wasteCatalog'

export type RecentSession = GuestSessionRecord | HistoryItem

interface RecentSessionCardProps {
  session: RecentSession | null
  isAuthenticated: boolean
  isLoading: boolean
  errorMessage?: string | null
}

const dateFormatter = new Intl.DateTimeFormat('vi-VN', {
  day: '2-digit',
  month: '2-digit',
  year: 'numeric',
  hour: '2-digit',
  minute: '2-digit',
})

function formatTimestamp(isoString: string): string {
  const date = new Date(isoString)
  if (Number.isNaN(date.getTime())) return ''
  return dateFormatter.format(date)
}

export function RecentSessionCard({
  session,
  isAuthenticated,
  isLoading,
  errorMessage,
}: RecentSessionCardProps) {
  return (
    <Card>
      <CardHeader className="pb-3">
        <div className="flex items-center justify-between gap-2">
          <CardTitle className="flex items-center gap-2 text-base font-bold">
            <Clock className="size-4 text-primary-dark" aria-hidden="true" />
            <span>{isAuthenticated ? 'Phiên lưu gần đây' : 'Phiên gần nhất (Khách)'}</span>
          </CardTitle>
          {isAuthenticated && (
            <Link
              to="/management"
              className="-my-2 inline-flex min-h-11 items-center gap-1 rounded-lg px-1.5 text-xs font-semibold text-primary-dark hover:underline focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
            >
              <span>Tất cả</span>
              <ArrowRight className="size-3.5" aria-hidden="true" />
            </Link>
          )}
        </div>
        <CardDescription>
          {isAuthenticated
            ? 'Bản ghi mới nhất đã lưu trong cơ sở dữ liệu tài khoản.'
            : 'Chỉ giữ duy nhất 1 phiên gần nhất trên trình duyệt này.'}
        </CardDescription>
      </CardHeader>

      <CardContent>
        {isLoading ? (
          <div
            role="status"
            aria-busy="true"
            aria-label="Đang tải phiên gần nhất"
            className="space-y-3 rounded-xl border border-border bg-muted/30 p-4"
          >
            <div className="flex items-center justify-between">
              <div className="h-6 w-28 animate-pulse rounded-full bg-muted" />
              <div className="h-5 w-20 animate-pulse rounded-md bg-muted" />
            </div>
            <div className="h-4 w-3/4 animate-pulse rounded-md bg-muted" />
            <div className="h-4 w-1/2 animate-pulse rounded-md bg-muted" />
          </div>
        ) : errorMessage ? (
          <div
            role="alert"
            className="rounded-xl border border-destructive/30 bg-destructive/5 px-4 py-3 text-xs text-destructive"
          >
            {errorMessage}
          </div>
        ) : !session ? (
          <div
            role="status"
            className="flex flex-col items-center justify-center rounded-xl border border-dashed border-border bg-muted/40 px-4 py-8 text-center"
          >
            <ScanLine
              className="mb-2.5 size-8 text-muted-foreground/70"
              aria-hidden="true"
            />
            <p className="text-sm font-semibold text-foreground">
              Chưa có phiên phân loại nào
            </p>
            <p className="mt-1 max-w-xs text-xs text-muted-foreground">
              Tải ảnh hoặc chụp trực tiếp ở khung quét AI rồi bấm Lưu để xem kết quả tại đây.
            </p>
          </div>
        ) : (
          <RecentSessionDetails session={session} />
        )}
      </CardContent>
    </Card>
  )
}

function RecentSessionDetails({ session }: { session: RecentSession }) {
  const category = WASTE_CATALOG[session.label]
  const timestamp = formatTimestamp(session.created_at)

  return (
    <div className="space-y-3.5 rounded-xl border border-border bg-muted/25 p-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="flex flex-wrap items-center gap-2">
          <Badge
            variant="outline"
            className={cn('h-7 rounded-full px-3 text-xs font-bold', category.badgeClassName)}
          >
            {category.nameVi}
          </Badge>
          <span
            className={cn(
              'inline-flex items-center gap-1 text-xs font-semibold',
              session.recyclable ? 'text-primary-dark' : 'text-destructive',
            )}
          >
            {session.recyclable ? (
              <Recycle className="size-3.5" aria-hidden="true" />
            ) : (
              <Trash2 className="size-3.5" aria-hidden="true" />
            )}
            <span>{session.recyclable ? 'Tái chế được' : 'Không tái chế'}</span>
          </span>
        </div>

        <span className="text-base font-extrabold text-primary-dark">
          {formatVnd(session.estimated_value)}
        </span>
      </div>

      <dl className="grid grid-cols-2 gap-x-4 gap-y-2 text-xs">
        <div>
          <dt className="text-muted-foreground">Số lượng / Khối lượng</dt>
          <dd className="mt-0.5 font-semibold text-foreground">
            {formatQuantity(session.quantity, session.unit, session.label)}
          </dd>
        </div>
        <div>
          <dt className="text-muted-foreground">Độ tin cậy AI</dt>
          <dd className="mt-0.5 font-semibold text-foreground">
            {formatConfidencePercent(session.confidence)}
          </dd>
        </div>
        {session.filename && (
          <div className="col-span-2">
            <dt className="text-muted-foreground">Tệp ảnh</dt>
            <dd className="mt-0.5 truncate font-medium text-foreground" title={session.filename}>
              {session.filename}
            </dd>
          </div>
        )}
        {session.note && (
          <div className="col-span-2">
            <dt className="text-muted-foreground">Ghi chú</dt>
            <dd className="mt-0.5 break-words font-medium text-foreground">{session.note}</dd>
          </div>
        )}
      </dl>

      {timestamp && (
        <p className="border-t border-border/70 pt-2 text-[11px] text-muted-foreground">
          Lưu lúc {timestamp}
        </p>
      )}
    </div>
  )
}
