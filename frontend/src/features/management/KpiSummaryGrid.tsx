import { Layers, Percent, Wallet } from 'lucide-react'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import {
  formatPercentRate,
  formatTotalsHint,
} from '@/features/management/formatters'
import type { HistorySummaryResponse } from '@/lib/api'
import { formatVnd } from '@/lib/wasteCatalog'

interface KpiSummaryGridProps {
  summary: HistorySummaryResponse | null
  isLoading: boolean
}

export function KpiSummaryGrid({ summary, isLoading }: KpiSummaryGridProps) {
  if (isLoading && !summary) {
    return (
      <section
        aria-label="Đang tải chỉ số tổng quan"
        aria-busy="true"
        role="status"
        className="grid grid-cols-1 gap-4 sm:grid-cols-3"
      >
        {[0, 1, 2].map((idx) => (
          <Card key={idx}>
            <CardHeader className="flex flex-row items-center justify-between gap-2 pb-2">
              <div className="h-4 w-32 animate-pulse rounded-md bg-muted" />
              <div className="size-9 animate-pulse rounded-xl bg-muted" />
            </CardHeader>
            <CardContent className="space-y-2">
              <div className="h-8 w-28 animate-pulse rounded-md bg-muted" />
              <div className="h-3.5 w-44 animate-pulse rounded-md bg-muted" />
            </CardContent>
          </Card>
        ))}
      </section>
    )
  }

  const cards = [
    {
      title: 'Tổng tiền tiết kiệm',
      value: summary ? formatVnd(summary.total_estimated_value) : '0 đ',
      hint: summary
        ? formatTotalsHint(summary.total_items, summary.total_kg)
        : 'Tính theo đơn giá chuẩn từ Backend',
      icon: Wallet,
      accent: true,
    },
    {
      title: 'Tổng số lần phân loại',
      value: summary ? `${summary.total_sessions.toLocaleString('vi-VN')} lần` : '0 lần',
      hint: summary
        ? `${summary.recyclable_sessions.toLocaleString('vi-VN')} phiên có thể tái chế`
        : 'Chưa có phiên phân loại',
      icon: Layers,
      accent: false,
    },
    {
      title: 'Tỷ lệ tái chế',
      value: summary ? formatPercentRate(summary.recyclable_rate) : '0%',
      hint: 'Tỷ lệ phiên có thể bán ve chai',
      icon: Percent,
      accent: false,
    },
  ] as const

  return (
    <section aria-label="Tổng quan chỉ số">
      <div className="grid grid-cols-1 gap-4 sm:grid-cols-3">
        {cards.map(({ title, value, hint, icon: Icon, accent }) => (
          <Card key={title}>
            <CardHeader className="flex flex-row items-center justify-between gap-2 pb-2">
              <CardTitle className="text-sm font-semibold text-muted-foreground">
                {title}
              </CardTitle>
              <span
                className="flex size-9 shrink-0 items-center justify-center rounded-xl bg-primary-light text-primary-dark"
                aria-hidden="true"
              >
                <Icon className="size-4" />
              </span>
            </CardHeader>
            <CardContent className="space-y-1">
              <p
                className={
                  accent
                    ? 'text-2xl font-extrabold tracking-tight text-primary-dark'
                    : 'text-2xl font-extrabold tracking-tight text-foreground'
                }
              >
                {value}
              </p>
              <p className="text-xs text-muted-foreground">{hint}</p>
            </CardContent>
          </Card>
        ))}
      </div>
    </section>
  )
}
