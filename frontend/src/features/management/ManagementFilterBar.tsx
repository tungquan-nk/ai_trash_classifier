import { RotateCcw, Search, X } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { Card, CardContent } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '@/components/ui/select'
import { Tabs, TabsList, TabsTrigger } from '@/components/ui/tabs'
import {
  PERIOD_OPTIONS,
  WASTE_TYPE_FILTER_ITEMS,
} from '@/features/management/formatters'
import type { HistoryPeriod } from '@/lib/api'
import { WASTE_LIST, type WasteLabel } from '@/lib/wasteCatalog'

interface ManagementFilterBarProps {
  period: HistoryPeriod
  wasteType: WasteLabel | null
  search: string
  hasActiveFilters: boolean
  onPeriodChange: (period: HistoryPeriod) => void
  onWasteTypeChange: (wasteType: WasteLabel | null) => void
  onSearchChange: (search: string) => void
  onResetFilters: () => void
}

export function ManagementFilterBar({
  period,
  wasteType,
  search,
  hasActiveFilters,
  onPeriodChange,
  onWasteTypeChange,
  onSearchChange,
  onResetFilters,
}: ManagementFilterBarProps) {
  const selectValue: 'all' | WasteLabel = wasteType ?? 'all'

  return (
    <Card>
      <CardContent className="flex flex-col gap-3 py-4 lg:flex-row lg:items-center lg:justify-between">
        <Tabs
          value={period}
          onValueChange={(value) => {
            if (
              value === 'week' ||
              value === 'month' ||
              value === 'year' ||
              value === 'all'
            ) {
              onPeriodChange(value)
            }
          }}
          className="w-full lg:w-auto"
        >
          <TabsList
            aria-label="Lọc theo khoảng thời gian"
            className="grid h-13 w-full grid-cols-4 rounded-xl bg-muted p-1 sm:h-11 lg:w-auto"
          >
            {PERIOD_OPTIONS.map((opt) => (
              <TabsTrigger
                key={opt.value}
                value={opt.value}
                className="rounded-lg px-3 text-xs font-semibold sm:px-4"
              >
                {opt.label}
              </TabsTrigger>
            ))}
          </TabsList>
        </Tabs>

        <div className="flex flex-1 flex-col gap-2.5 sm:flex-row sm:items-center lg:max-w-xl lg:justify-end">
          <div className="w-full sm:w-48">
            <Select
              value={selectValue}
              items={WASTE_TYPE_FILTER_ITEMS}
              onValueChange={(nextValue) => {
                if (!nextValue || nextValue === 'all') {
                  onWasteTypeChange(null)
                } else {
                  onWasteTypeChange(nextValue as WasteLabel)
                }
              }}
            >
              <SelectTrigger
                id="management-waste-filter"
                aria-label="Lọc theo loại rác"
                className="w-full"
              >
                <SelectValue />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="all">{WASTE_TYPE_FILTER_ITEMS.all}</SelectItem>
                {WASTE_LIST.map((item) => (
                  <SelectItem key={item.key} value={item.key}>
                    {item.nameVi}
                  </SelectItem>
                ))}
              </SelectContent>
            </Select>
          </div>

          <div className="relative flex-1">
            <Search
              className="pointer-events-none absolute top-1/2 left-3.5 size-4 -translate-y-1/2 text-muted-foreground"
              aria-hidden="true"
            />
            <Input
              id="management-search-input"
              type="search"
              aria-label="Tìm kiếm theo loại rác, tên tệp hoặc ghi chú"
              placeholder="Tìm tên tệp, ghi chú..."
              value={search}
              onChange={(event) => onSearchChange(event.target.value)}
              className="pr-11 pl-10 sm:pr-9"
            />
            {search.length > 0 && (
              <button
                type="button"
                onClick={() => onSearchChange('')}
                aria-label="Xóa từ khóa tìm kiếm"
                className="absolute top-1/2 right-0 flex size-11 -translate-y-1/2 items-center justify-center rounded-lg text-muted-foreground hover:bg-muted hover:text-foreground focus-visible:outline-none focus-visible:ring-3 focus-visible:ring-ring/50 sm:right-1.5 sm:size-8"
              >
                <X className="size-4" aria-hidden="true" />
              </button>
            )}
          </div>

          {hasActiveFilters && (
            <Button
              type="button"
              variant="outline"
              onClick={onResetFilters}
              className="shrink-0"
            >
              <RotateCcw className="size-4" aria-hidden="true" />
              <span>Đặt lại</span>
            </Button>
          )}
        </div>
      </CardContent>
    </Card>
  )
}
