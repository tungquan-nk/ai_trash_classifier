import { PackageCheck, Recycle } from 'lucide-react'
import { Badge } from '@/components/ui/badge'
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from '@/components/ui/card'
import { formatBasketQuantity } from '@/features/management/formatters'
import type { ScrapBasketItem } from '@/lib/api'
import { cn } from '@/lib/utils'
import { formatVnd, WASTE_CATALOG } from '@/lib/wasteCatalog'

interface ScrapBasketCardProps {
  items: ScrapBasketItem[]
  isLoading: boolean
  hasActiveFilters: boolean
}

export function ScrapBasketCard({
  items,
  isLoading,
  hasActiveFilters,
}: ScrapBasketCardProps) {
  const maxValue = items.reduce(
    (max, item) => Math.max(max, item.total_estimated_value),
    0,
  )

  return (
    <Card className="flex flex-col">
      <CardHeader className="pb-3">
        <div className="flex items-center justify-between gap-2">
          <CardTitle className="flex items-center gap-2 text-base font-bold">
            <Recycle className="size-4 text-primary-dark" aria-hidden="true" />
            <span>Giỏ ve chai hiện tại</span>
          </CardTitle>
          <Badge variant="outline" className="border-primary/35 bg-primary-light/60 text-primary-dark">
            {items.length} nhóm
          </Badge>
        </div>
        <CardDescription>
          Tổng hợp số lượng/kg và giá trị dự kiến theo từng loại tái chế/thu gom (loại trừ pin, rác hữu cơ và rác thường).
        </CardDescription>
      </CardHeader>

      <CardContent className="flex-1">
        {isLoading && items.length === 0 ? (
          <div
            role="status"
            aria-busy="true"
            aria-label="Đang tải giỏ ve chai"
            className="space-y-3"
          >
            {[0, 1, 2].map((idx) => (
              <div
                key={idx}
                className="space-y-2 rounded-xl border border-border bg-muted/25 p-3.5"
              >
                <div className="flex items-center justify-between">
                  <div className="h-6 w-24 animate-pulse rounded-full bg-muted" />
                  <div className="h-5 w-20 animate-pulse rounded-md bg-muted" />
                </div>
                <div className="h-2 w-full animate-pulse rounded-full bg-muted" />
              </div>
            ))}
          </div>
        ) : items.length === 0 ? (
          <div
            role="status"
            className="flex min-h-48 flex-col items-center justify-center rounded-xl border border-dashed border-border bg-muted/40 px-4 py-8 text-center"
          >
            <PackageCheck
              className="mb-2.5 size-8 text-muted-foreground/70"
              aria-hidden="true"
            />
            <p className="text-sm font-semibold text-foreground">
              Giỏ ve chai đang trống
            </p>
            <p className="mt-1 max-w-xs text-xs text-muted-foreground">
              {hasActiveFilters
                ? 'Không có vật phẩm tái chế nào khớp với bộ lọc hiện tại.'
                : 'Hãy quét và lưu rác tái chế hoặc thu gom (nhựa, kim loại, giấy, bìa carton, thủy tinh, quần áo, giày dép) để tích lũy giỏ ve chai.'}
            </p>
          </div>
        ) : (
          <ul className="space-y-3" aria-label="Danh sách nhóm ve chai">
            {items.map((entry) => {
              const info = WASTE_CATALOG[entry.label]
              const ratio =
                maxValue > 0
                  ? Math.max(8, Math.round((entry.total_estimated_value / maxValue) * 100))
                  : 0
              return (
                <li
                  key={entry.label}
                  className="space-y-2 rounded-xl border border-border bg-muted/20 p-3.5"
                >
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <div className="flex items-center gap-2">
                      <Badge
                        variant="outline"
                        className={cn(
                          'h-7 rounded-full px-3 text-xs font-bold',
                          info.badgeClassName,
                        )}
                      >
                        {info.nameVi}
                      </Badge>
                      <span className="text-xs text-muted-foreground">
                        {entry.session_count} phiên
                      </span>
                    </div>
                    <span className="text-sm font-extrabold text-primary-dark">
                      {formatVnd(entry.total_estimated_value)}
                    </span>
                  </div>

                  <div className="flex items-center justify-between gap-2 text-xs">
                    <span className="font-medium text-foreground">
                      {formatBasketQuantity(
                        entry.label,
                        entry.total_items,
                        entry.total_kg,
                      )}
                    </span>
                  </div>

                  <div className="h-1.5 w-full overflow-hidden rounded-full bg-border/70">
                    <div
                      className={cn('h-full rounded-full transition-all', info.accentDotClassName)}
                      style={{ width: `${ratio}%` }}
                    />
                  </div>
                </li>
              )
            })}
          </ul>
        )}
      </CardContent>
    </Card>
  )
}
