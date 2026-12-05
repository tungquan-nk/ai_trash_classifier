import * as React from 'react'
import { BarChart3, PieChart } from 'lucide-react'
import { Button } from '@/components/ui/button'
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from '@/components/ui/card'
import {
  formatBasketQuantity,
  formatFullDayVi,
  formatPercentRate,
  formatShortDayVi,
} from '@/features/management/formatters'
import type { DailySeriesPoint, ScrapBasketItem } from '@/lib/api'
import { cn } from '@/lib/utils'
import { formatVnd, WASTE_CATALOG } from '@/lib/wasteCatalog'

type ChartMode = 'time' | 'category'

interface SavingsOverviewChartProps {
  dailySeries: DailySeriesPoint[]
  scrapBasket: ScrapBasketItem[]
  totalEstimatedValue: number
  isLoading: boolean
  hasActiveFilters: boolean
}

export function SavingsOverviewChart({
  dailySeries,
  scrapBasket,
  totalEstimatedValue,
  isLoading,
  hasActiveFilters,
}: SavingsOverviewChartProps) {
  const [mode, setMode] = React.useState<ChartMode>('time')
  const [selectedDate, setSelectedDate] = React.useState<string | null>(null)

  const activePoint =
    dailySeries.find((point) => point.date === selectedDate) ??
    dailySeries[dailySeries.length - 1] ??
    null

  const maxDailyValue = dailySeries.reduce(
    (max, point) => Math.max(max, point.estimated_value),
    0,
  )

  return (
    <Card className="flex flex-col">
      <CardHeader className="pb-3">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div className="space-y-1">
            <CardTitle className="flex items-center gap-2 text-base font-bold">
              <BarChart3 className="size-4 text-primary-dark" aria-hidden="true" />
              <span>Biểu đồ tiết kiệm</span>
            </CardTitle>
            <CardDescription>
              {mode === 'time'
                ? 'Theo dõi số tiền tiết kiệm và số phiên qua từng ngày.'
                : 'Tỷ trọng tiền tiết kiệm theo từng nhóm rác tái chế.'}
            </CardDescription>
          </div>

          <div
            role="group"
            aria-label="Chế độ xem biểu đồ"
            className="inline-flex rounded-xl bg-muted p-1"
          >
            <Button
              type="button"
              size="sm"
              variant={mode === 'time' ? 'default' : 'ghost'}
              aria-pressed={mode === 'time'}
              onClick={() => setMode('time')}
              className="h-11 rounded-lg px-3 text-xs sm:h-9"
            >
              <BarChart3 className="size-3.5" aria-hidden="true" />
              <span>Theo thời gian</span>
            </Button>
            <Button
              type="button"
              size="sm"
              variant={mode === 'category' ? 'default' : 'ghost'}
              aria-pressed={mode === 'category'}
              onClick={() => setMode('category')}
              className="h-11 rounded-lg px-3 text-xs sm:h-9"
            >
              <PieChart className="size-3.5" aria-hidden="true" />
              <span>Theo loại rác</span>
            </Button>
          </div>
        </div>
      </CardHeader>

      <CardContent className="flex-1">
        {isLoading && dailySeries.length === 0 && scrapBasket.length === 0 ? (
          <div
            role="status"
            aria-busy="true"
            aria-label="Đang tải biểu đồ tiết kiệm"
            className="flex h-60 items-end gap-3 rounded-xl border border-border bg-muted/25 p-4"
          >
            {[40, 75, 55, 90, 65].map((height, idx) => (
              <div key={idx} className="flex flex-1 flex-col items-center gap-2">
                <div
                  className="w-full max-w-10 animate-pulse rounded-t-lg bg-muted"
                  style={{ height: `${height}%` }}
                />
                <div className="h-3 w-10 animate-pulse rounded bg-muted" />
              </div>
            ))}
          </div>
        ) : mode === 'time' ? (
          dailySeries.length === 0 ? (
            <ChartEmptyState hasActiveFilters={hasActiveFilters} />
          ) : (
            <div className="space-y-4">
              {activePoint && (
                <div className="flex flex-wrap items-center justify-between gap-2 rounded-xl border border-primary/25 bg-primary-light/45 px-3.5 py-2.5 text-xs">
                  <span className="font-semibold text-foreground">
                    Ngày {formatFullDayVi(activePoint.date)}
                  </span>
                  <div className="flex items-center gap-3">
                    <span className="text-muted-foreground">
                      {activePoint.sessions} phiên
                    </span>
                    <span className="font-extrabold text-primary-dark">
                      {formatVnd(activePoint.estimated_value)}
                    </span>
                  </div>
                </div>
              )}

              <div className="rounded-xl border border-border bg-muted/20 p-4">
                <div className="mb-2 flex items-center justify-between text-[11px] font-medium text-muted-foreground">
                  <span>Cao nhất: {formatVnd(maxDailyValue)}</span>
                  <span>{dailySeries.length} ngày có dữ liệu</span>
                </div>

                <div className="overflow-x-auto pb-1">
                  <div className="flex h-44 min-w-full items-end gap-2">
                    {dailySeries.map((point) => {
                      const heightPct =
                        maxDailyValue > 0 && point.estimated_value > 0
                          ? Math.max(10, Math.round((point.estimated_value / maxDailyValue) * 100))
                          : 4
                      const isSelected = activePoint?.date === point.date
                      return (
                        <button
                          key={point.date}
                          type="button"
                          onClick={() => setSelectedDate(point.date)}
                          aria-pressed={isSelected}
                          aria-label={`Ngày ${formatFullDayVi(point.date)}: ${formatVnd(point.estimated_value)}, ${point.sessions} phiên`}
                          className="group flex h-full min-w-11 flex-1 flex-col items-center justify-end gap-1.5 rounded-lg px-1 pt-2 focus-visible:outline-none focus-visible:ring-3 focus-visible:ring-ring/50"
                        >
                          <div className="flex w-full flex-1 items-end justify-center">
                            <span
                              className={cn(
                                'w-full max-w-10 rounded-t-lg transition-all',
                                point.estimated_value === 0
                                  ? 'bg-border'
                                  : isSelected
                                    ? 'bg-primary-dark ring-2 ring-primary/30'
                                    : 'bg-primary group-hover:bg-primary-dark/85',
                              )}
                              style={{ height: `${heightPct}%` }}
                            />
                          </div>
                          <span
                            className={cn(
                              'text-[11px] font-medium',
                              isSelected ? 'font-bold text-primary-dark' : 'text-muted-foreground',
                            )}
                          >
                            {formatShortDayVi(point.date)}
                          </span>
                        </button>
                      )
                    })}
                  </div>
                </div>
              </div>
            </div>
          )
        ) : scrapBasket.length === 0 ? (
          <ChartEmptyState hasActiveFilters={hasActiveFilters} />
        ) : (
          <div className="space-y-3 rounded-xl border border-border bg-muted/20 p-4">
            {scrapBasket.map((entry) => {
              const info = WASTE_CATALOG[entry.label]
              const share =
                totalEstimatedValue > 0
                  ? entry.total_estimated_value / totalEstimatedValue
                  : 0
              const widthPct = Math.max(4, Math.round(share * 100))

              return (
                <div key={entry.label} className="space-y-1.5">
                  <div className="flex flex-wrap items-center justify-between gap-2 text-xs">
                    <div className="flex items-center gap-2">
                      <span
                        className={cn('size-2.5 shrink-0 rounded-full', info.accentDotClassName)}
                        aria-hidden="true"
                      />
                      <span className="font-bold text-foreground">{info.nameVi}</span>
                      <span className="text-muted-foreground">
                        ({formatBasketQuantity(entry.label, entry.total_items, entry.total_kg)})
                      </span>
                    </div>
                    <div className="flex items-center gap-2">
                      <span className="text-muted-foreground">{formatPercentRate(share)}</span>
                      <span className="font-extrabold text-primary-dark">
                        {formatVnd(entry.total_estimated_value)}
                      </span>
                    </div>
                  </div>
                  <div className="h-2.5 w-full overflow-hidden rounded-full bg-border/70">
                    <div
                      className={cn('h-full rounded-full transition-all', info.accentDotClassName)}
                      style={{ width: `${widthPct}%` }}
                    />
                  </div>
                </div>
              )
            })}
          </div>
        )}
      </CardContent>
    </Card>
  )
}

function ChartEmptyState({ hasActiveFilters }: { hasActiveFilters: boolean }) {
  return (
    <div
      role="status"
      className="flex min-h-48 flex-col items-center justify-center rounded-xl border border-dashed border-border bg-muted/40 px-4 py-8 text-center"
    >
      <BarChart3 className="mb-2.5 size-8 text-muted-foreground/70" aria-hidden="true" />
      <p className="text-sm font-semibold text-foreground">
        Chưa có dữ liệu biểu đồ
      </p>
      <p className="mt-1 max-w-xs text-xs text-muted-foreground">
        {hasActiveFilters
          ? 'Thử đổi khoảng thời gian hoặc đặt lại bộ lọc để xem dữ liệu.'
          : 'Sau khi quét và lưu phiên phân loại, biểu đồ tiết kiệm sẽ tự động hiển thị tại đây.'}
      </p>
    </div>
  )
}
