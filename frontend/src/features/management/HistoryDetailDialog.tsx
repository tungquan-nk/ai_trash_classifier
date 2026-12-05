import * as React from 'react'
import { Loader2, Recycle, Trash2 } from 'lucide-react'
import { Badge } from '@/components/ui/badge'
import { Button } from '@/components/ui/button'
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from '@/components/ui/dialog'
import { formatDateTimeVi } from '@/features/management/formatters'
import type { HistoryItem } from '@/lib/api'
import { cn } from '@/lib/utils'
import {
  formatConfidencePercent,
  formatQuantity,
  formatVnd,
  WASTE_CATALOG,
} from '@/lib/wasteCatalog'

interface HistoryDetailDialogProps {
  item: HistoryItem | null
  open: boolean
  isDeleting: boolean
  deleteError: string | null
  onOpenChange: (open: boolean) => void
  onDelete: (historyId: number) => Promise<void>
}

export function HistoryDetailDialog({
  item,
  open,
  isDeleting,
  deleteError,
  onOpenChange,
  onDelete,
}: HistoryDetailDialogProps) {
  const [confirmingItemId, setConfirmingItemId] = React.useState<number | null>(null)
  const isConfirming = Boolean(item && confirmingItemId === item.id)

  const handleOpenChange = (nextOpen: boolean) => {
    if (!nextOpen && isDeleting) return
    if (!nextOpen) {
      setConfirmingItemId(null)
    }
    onOpenChange(nextOpen)
  }

  if (!item) return null

  const category = WASTE_CATALOG[item.label]

  return (
    <Dialog open={open} onOpenChange={handleOpenChange}>
      <DialogContent className="sm:max-w-md">
        <DialogHeader>
          <div className="flex flex-wrap items-center gap-2 pr-8">
            <Badge
              variant="outline"
              className={cn('h-7 rounded-full px-3 text-xs font-bold', category.badgeClassName)}
            >
              {category.nameVi}
            </Badge>
            <Badge
              variant="outline"
              className={cn(
                'h-7 rounded-full px-2.5 text-xs font-semibold',
                item.recyclable
                  ? 'border-primary/35 bg-primary-light text-primary-dark'
                  : 'border-destructive/30 bg-destructive/10 text-destructive',
              )}
            >
              {item.recyclable ? (
                <Recycle className="size-3.5" aria-hidden="true" />
              ) : (
                <Trash2 className="size-3.5" aria-hidden="true" />
              )}
              <span>{item.recyclable ? 'Tái chế được' : 'Không tái chế'}</span>
            </Badge>
          </div>
          <DialogTitle className="pt-1 text-lg font-bold">
            Chi tiết phiên phân loại #{item.id}
          </DialogTitle>
          <DialogDescription>
            Lưu lúc {formatDateTimeVi(item.created_at)}
          </DialogDescription>
        </DialogHeader>

        <div className="space-y-4">
          <div className="flex items-center justify-between rounded-xl border border-primary/25 bg-primary-light/45 px-4 py-3">
            <span className="text-xs font-semibold text-primary-dark">
              Tiền tiết kiệm ước tính
            </span>
            <span className="text-xl font-extrabold text-primary-dark">
              {formatVnd(item.estimated_value)}
            </span>
          </div>

          <dl className="grid grid-cols-2 gap-3 rounded-xl border border-border bg-muted/25 p-4 text-xs">
            <div>
              <dt className="text-muted-foreground">Số lượng / Khối lượng</dt>
              <dd className="mt-0.5 font-semibold text-foreground">
                {formatQuantity(item.quantity, item.unit, item.label)}
              </dd>
            </div>
            <div>
              <dt className="text-muted-foreground">Độ tin cậy AI</dt>
              <dd className="mt-0.5 font-semibold text-foreground">
                {formatConfidencePercent(item.confidence)}
              </dd>
            </div>
            <div className="col-span-2">
              <dt className="text-muted-foreground">Tệp ảnh</dt>
              <dd className="mt-0.5 break-all font-medium text-foreground">
                {item.filename || 'Không có tên tệp'}
              </dd>
            </div>
            <div className="col-span-2">
              <dt className="text-muted-foreground">Ghi chú</dt>
              <dd className="mt-0.5 break-words font-medium text-foreground">
                {item.note || 'Không có ghi chú'}
              </dd>
            </div>
          </dl>

          {deleteError && (
            <div
              role="alert"
              className="rounded-xl border border-destructive/35 bg-destructive/5 px-3.5 py-2.5 text-xs font-medium text-destructive"
            >
              {deleteError}
            </div>
          )}
        </div>

        <DialogFooter className="sm:justify-between">
          {!isConfirming ? (
            <>
              <Button
                type="button"
                variant="outline"
                onClick={() => handleOpenChange(false)}
                disabled={isDeleting}
              >
                Đóng
              </Button>
              <Button
                type="button"
                variant="destructive"
                onClick={() => setConfirmingItemId(item.id)}
                disabled={isDeleting}
              >
                <Trash2 className="size-4" aria-hidden="true" />
                <span>Xóa phiên</span>
              </Button>
            </>
          ) : (
            <>
              <Button
                type="button"
                variant="outline"
                onClick={() => setConfirmingItemId(null)}
                disabled={isDeleting}
              >
                Hủy
              </Button>
              <Button
                type="button"
                variant="destructive"
                onClick={() => void onDelete(item.id)}
                disabled={isDeleting}
              >
                {isDeleting ? (
                  <Loader2 className="size-4 animate-spin" aria-hidden="true" />
                ) : (
                  <Trash2 className="size-4" aria-hidden="true" />
                )}
                <span>{isDeleting ? 'Đang xóa...' : 'Xác nhận xóa'}</span>
              </Button>
            </>
          )}
        </DialogFooter>
      </DialogContent>
    </Dialog>
  )
}
