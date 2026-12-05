import { ChevronLeft, ChevronRight, Eye, History, RotateCcw, ScanLine } from 'lucide-react'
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
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/table'
import { formatDateTimeVi } from '@/features/management/formatters'
import type { HistoryItem } from '@/lib/api'
import { cn } from '@/lib/utils'
import {
  formatConfidencePercent,
  formatQuantity,
  formatVnd,
  WASTE_CATALOG,
} from '@/lib/wasteCatalog'

interface HistoryListSectionProps {
  items: HistoryItem[]
  total: number
  page: number
  totalPages: number
  isLoading: boolean
  hasActiveFilters: boolean
  onSelectItem: (item: HistoryItem) => void
  onPageChange: (page: number) => void
  onResetFilters: () => void
}

export function HistoryListSection({
  items,
  total,
  page,
  totalPages,
  isLoading,
  hasActiveFilters,
  onSelectItem,
  onPageChange,
  onResetFilters,
}: HistoryListSectionProps) {
  return (
    <Card>
      <CardHeader className="pb-3">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div className="space-y-1">
            <CardTitle className="flex items-center gap-2 text-base font-bold">
              <History className="size-4 text-primary-dark" aria-hidden="true" />
              <span>Lịch sử phân loại</span>
            </CardTitle>
            <CardDescription>
              Chọn một phiên để xem thông tin chi tiết hoặc xóa khỏi tài khoản.
            </CardDescription>
          </div>
          <Badge variant="secondary" className="font-semibold">
            {total.toLocaleString('vi-VN')} phiên
          </Badge>
        </div>
      </CardHeader>

      <CardContent className="space-y-4">
        {isLoading && items.length === 0 ? (
          <div
            role="status"
            aria-busy="true"
            aria-label="Đang tải danh sách lịch sử"
            className="space-y-2.5"
          >
            {[0, 1, 2, 3].map((idx) => (
              <div
                key={idx}
                className="h-14 w-full animate-pulse rounded-xl bg-muted"
              />
            ))}
          </div>
        ) : items.length === 0 ? (
          <div
            role="status"
            className="flex flex-col items-center justify-center rounded-xl border border-dashed border-border bg-muted/40 px-4 py-10 text-center"
          >
            <History className="mb-2.5 size-8 text-muted-foreground/70" aria-hidden="true" />
            <p className="text-sm font-semibold text-foreground">
              {hasActiveFilters ? 'Không tìm thấy phiên phân loại phù hợp' : 'Chưa có lịch sử phân loại nào'}
            </p>
            <p className="mt-1 max-w-sm text-xs text-muted-foreground">
              {hasActiveFilters
                ? 'Hãy thử xóa từ khóa tìm kiếm hoặc chọn bộ lọc thời gian rộng hơn.'
                : 'Bắt đầu quét một món rác ở Trang chủ và bấm Lưu để ghi nhận vào tài khoản.'}
            </p>
            <div className="mt-4">
              {hasActiveFilters ? (
                <Button type="button" variant="outline" onClick={onResetFilters}>
                  <RotateCcw className="size-4" aria-hidden="true" />
                  <span>Đặt lại bộ lọc</span>
                </Button>
              ) : (
                <Link to="/" className={buttonVariants({ variant: 'default' })}>
                  <ScanLine className="size-4" aria-hidden="true" />
                  <span>Quét rác ngay</span>
                </Link>
              )}
            </div>
          </div>
        ) : (
          <>
            {/* Desktop Table */}
            <div className="hidden md:block">
              <Table>
                <TableHeader>
                  <TableRow>
                    <TableHead>Thời gian</TableHead>
                    <TableHead>Loại rác</TableHead>
                    <TableHead>Số lượng / Khối lượng</TableHead>
                    <TableHead>Độ tin cậy</TableHead>
                    <TableHead>Tiết kiệm</TableHead>
                    <TableHead>Ghi chú / Tệp</TableHead>
                    <TableHead className="text-right">Thao tác</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {items.map((item) => {
                    const info = WASTE_CATALOG[item.label]
                    const subtitle = item.note || item.filename || '—'
                    return (
                      <TableRow key={item.id}>
                        <TableCell className="text-xs text-muted-foreground">
                          {formatDateTimeVi(item.created_at)}
                        </TableCell>
                        <TableCell>
                          <Badge
                            variant="outline"
                            className={cn(
                              'h-7 rounded-full px-3 text-xs font-bold',
                              info.badgeClassName,
                            )}
                          >
                            {info.nameVi}
                          </Badge>
                        </TableCell>
                        <TableCell className="font-semibold text-foreground">
                          {formatQuantity(item.quantity, item.unit, item.label)}
                        </TableCell>
                        <TableCell className="text-xs font-medium text-muted-foreground">
                          {formatConfidencePercent(item.confidence)}
                        </TableCell>
                        <TableCell className="font-extrabold text-primary-dark">
                          {formatVnd(item.estimated_value)}
                        </TableCell>
                        <TableCell className="max-w-48 truncate text-xs text-muted-foreground" title={subtitle}>
                          {subtitle}
                        </TableCell>
                        <TableCell className="text-right">
                          <Button
                            type="button"
                            size="sm"
                            variant="outline"
                            onClick={() => onSelectItem(item)}
                            aria-label={`Xem chi tiết phiên ${info.nameVi} lúc ${formatDateTimeVi(item.created_at)}`}
                          >
                            <Eye className="size-3.5" aria-hidden="true" />
                            <span>Chi tiết</span>
                          </Button>
                        </TableCell>
                      </TableRow>
                    )
                  })}
                </TableBody>
              </Table>
            </div>

            {/* Mobile Card List */}
            <ul className="space-y-2.5 md:hidden" aria-label="Danh sách phiên phân loại">
              {items.map((item) => {
                const info = WASTE_CATALOG[item.label]
                const subtitle = item.note || item.filename
                return (
                  <li key={item.id}>
                    <button
                      type="button"
                      onClick={() => onSelectItem(item)}
                      className="w-full rounded-xl border border-border bg-card p-3.5 text-left transition-colors hover:bg-muted/40 focus-visible:outline-none focus-visible:ring-3 focus-visible:ring-ring/50"
                    >
                      <div className="flex items-center justify-between gap-2">
                        <Badge
                          variant="outline"
                          className={cn(
                            'h-7 rounded-full px-3 text-xs font-bold',
                            info.badgeClassName,
                          )}
                        >
                          {info.nameVi}
                        </Badge>
                        <div className="flex items-center gap-1.5">
                          <span className="text-sm font-extrabold text-primary-dark">
                            {formatVnd(item.estimated_value)}
                          </span>
                          <ChevronRight className="size-4 text-muted-foreground" aria-hidden="true" />
                        </div>
                      </div>

                      <div className="mt-2.5 flex flex-wrap items-center justify-between gap-2 text-xs">
                        <span className="font-semibold text-foreground">
                          {formatQuantity(item.quantity, item.unit, item.label)} ·{' '}
                          <span className="font-normal text-muted-foreground">
                            {formatConfidencePercent(item.confidence)}
                          </span>
                        </span>
                        <span className="text-muted-foreground">
                          {formatDateTimeVi(item.created_at)}
                        </span>
                      </div>

                      {subtitle && (
                        <p className="mt-1.5 truncate text-xs text-muted-foreground">
                          {subtitle}
                        </p>
                      )}
                    </button>
                  </li>
                )
              })}
            </ul>

            {/* Pagination */}
            {totalPages > 1 && (
              <div className="flex flex-wrap items-center justify-between gap-3 border-t border-border pt-4">
                <p className="text-xs font-medium text-muted-foreground">
                  Trang <strong className="text-foreground">{page}</strong> / {totalPages}
                </p>
                <div className="flex items-center gap-2">
                  <Button
                    type="button"
                    size="sm"
                    variant="outline"
                    onClick={() => onPageChange(page - 1)}
                    disabled={page <= 1}
                    className="h-11 sm:h-9"
                  >
                    <ChevronLeft className="size-4" aria-hidden="true" />
                    <span>Trước</span>
                  </Button>
                  <Button
                    type="button"
                    size="sm"
                    variant="outline"
                    onClick={() => onPageChange(page + 1)}
                    disabled={page >= totalPages}
                    className="h-11 sm:h-9"
                  >
                    <span>Sau</span>
                    <ChevronRight className="size-4" aria-hidden="true" />
                  </Button>
                </div>
              </div>
            )}
          </>
        )}
      </CardContent>
    </Card>
  )
}
