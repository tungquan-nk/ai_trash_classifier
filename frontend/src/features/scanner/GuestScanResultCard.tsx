import {
  AlertTriangle,
  ArrowRight,
  Check,
  Lightbulb,
  Recycle,
  RotateCcw,
  Sparkles,
  Trash2,
} from 'lucide-react'
import { Link } from 'react-router-dom'
import { Badge } from '@/components/ui/badge'
import { Button, buttonVariants } from '@/components/ui/button'
import type { PredictionResponse } from '@/lib/api'
import { cn } from '@/lib/utils'
import {
  formatConfidencePercent,
  isWasteLabel,
  LOW_CONFIDENCE_THRESHOLD,
  WASTE_CATALOG,
} from '@/lib/wasteCatalog'

interface GuestScanResultCardProps {
  prediction: PredictionResponse
  selectedIndex: number
  onSelectIndex: (index: number) => void
  onResetScan: () => void
}

export function GuestScanResultCard({
  prediction,
  selectedIndex,
  onSelectIndex,
  onResetScan,
}: GuestScanResultCardProps) {
  const candidates = prediction.predictions.slice(0, 3)
  const topCandidate = candidates[0]
  const safeIndex = selectedIndex >= 0 && selectedIndex < candidates.length ? selectedIndex : 0
  const activeCandidate = candidates[safeIndex] ?? topCandidate
  const activeCategory = isWasteLabel(activeCandidate.label)
    ? WASTE_CATALOG[activeCandidate.label]
    : null

  const isLowConfidence = topCandidate.confidence < LOW_CONFIDENCE_THRESHOLD
  const topLabelIsUnknown = !isWasteLabel(topCandidate.label)
  const showCandidatePicker = (isLowConfidence || topLabelIsUnknown) && candidates.length > 1
  const confidencePercent = Math.round(Math.max(0, Math.min(1, activeCandidate.confidence)) * 100)

  return (
    <section
      aria-label="Kết quả nhận diện AI (Chế độ Khách)"
      className="space-y-4 rounded-2xl border border-primary/25 bg-card p-5 shadow-xs"
    >
      <div className="space-y-3">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div className="flex items-center gap-2">
            <Sparkles className="size-4 text-primary-dark" aria-hidden="true" />
            <h2 className="text-base font-bold text-foreground">Kết quả nhận diện AI</h2>
          </div>
          <span className="text-xs font-semibold text-muted-foreground">
            Độ tin cậy:{' '}
            <strong
              className={cn(
                'font-bold',
                activeCandidate.confidence < LOW_CONFIDENCE_THRESHOLD
                  ? 'text-warning-foreground'
                  : 'text-primary-dark',
              )}
            >
              {formatConfidencePercent(activeCandidate.confidence)}
            </strong>
          </span>
        </div>

        {activeCategory ? (
          <div className="space-y-2.5 rounded-xl border border-border bg-muted/30 p-4">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <div className="flex flex-wrap items-center gap-2">
                <Badge
                  variant="outline"
                  className={cn(
                    'h-8 rounded-full px-3.5 text-sm font-bold',
                    activeCategory.badgeClassName,
                  )}
                >
                  {activeCategory.nameVi}
                </Badge>
                <Badge
                  variant="outline"
                  className={cn(
                    'h-7 rounded-full px-2.5 text-xs font-semibold',
                    activeCategory.recyclable
                      ? 'border-primary/35 bg-primary-light text-primary-dark'
                      : 'border-destructive/30 bg-destructive/10 text-destructive',
                  )}
                >
                  {activeCategory.recyclable ? (
                    <Recycle className="size-3.5" aria-hidden="true" />
                  ) : (
                    <Trash2 className="size-3.5" aria-hidden="true" />
                  )}
                  <span>{activeCategory.recyclable ? 'Có thể tái chế' : 'Không tái chế'}</span>
                </Badge>
              </div>
              <span className="font-mono text-xs text-muted-foreground">{activeCategory.key}</span>
            </div>

            <div className="h-2 w-full overflow-hidden rounded-full bg-border/80">
              <div
                className={cn(
                  'h-full rounded-full transition-all',
                  activeCandidate.confidence < LOW_CONFIDENCE_THRESHOLD
                    ? 'bg-warning'
                    : 'bg-primary',
                )}
                style={{ width: `${confidencePercent}%` }}
              />
            </div>

            <p className="text-xs leading-relaxed text-muted-foreground">
              {activeCategory.disposalTip}
            </p>
          </div>
        ) : (
          <div
            role="alert"
            className="flex items-start gap-3 rounded-xl border border-destructive/35 bg-destructive/5 p-4 text-sm text-destructive"
          >
            <AlertTriangle className="mt-0.5 size-5 shrink-0" aria-hidden="true" />
            <div className="space-y-1">
              <p className="font-bold">
                Nhãn AI chưa được hỗ trợ: <code className="font-mono">{activeCandidate.label}</code>
              </p>
              <p className="text-xs text-destructive/90">
                Hệ thống không tự chuyển sang nhóm Rác thải. Hãy chọn một nhãn hợp lệ khác từ gợi ý bên dưới (nếu có) hoặc chụp lại ảnh rõ hơn.
              </p>
            </div>
          </div>
        )}
      </div>

      {showCandidatePicker && (
        <div className="space-y-2.5 rounded-xl border border-warning/40 bg-warning-light/65 p-4">
          <div className="flex items-start gap-2 text-warning-foreground">
            <AlertTriangle className="mt-0.5 size-4 shrink-0" aria-hidden="true" />
            <div className="space-y-0.5">
              <p className="text-sm font-bold">
                {topLabelIsUnknown
                  ? 'Chọn nhãn hợp lệ từ gợi ý của AI'
                  : 'Độ tin cậy dưới 70% — xác nhận lại nhãn đúng'}
              </p>
              <p className="text-xs text-warning-foreground/90">
                Chọn 1 trong {candidates.length} gợi ý hàng đầu từ mô hình:
              </p>
            </div>
          </div>

          <div
            role="radiogroup"
            aria-label="Chọn nhãn gợi ý từ AI"
            className="grid grid-cols-1 gap-2 sm:grid-cols-3"
          >
            {candidates.map((item, idx) => {
              const info = isWasteLabel(item.label) ? WASTE_CATALOG[item.label] : null
              const isSelected = idx === safeIndex
              return (
                <button
                  key={`${item.label}-${idx}`}
                  type="button"
                  role="radio"
                  aria-checked={isSelected}
                  onClick={() => onSelectIndex(idx)}
                  className={cn(
                    'flex min-h-11 items-center justify-between gap-2 rounded-xl border px-3 py-2 text-left text-xs transition-all focus-visible:outline-none focus-visible:ring-3 focus-visible:ring-ring/50',
                    isSelected
                      ? 'border-primary bg-card font-bold text-foreground ring-2 ring-primary/25'
                      : 'border-warning/30 bg-card/80 font-medium text-foreground/85 hover:bg-card',
                  )}
                >
                  <span className="min-w-0 truncate">
                    <span className="block truncate">
                      {info ? info.nameVi : `Nhãn lạ: ${item.label}`}
                    </span>
                    <span className="text-[11px] font-normal text-muted-foreground">
                      {formatConfidencePercent(item.confidence)}
                    </span>
                  </span>
                  {isSelected && (
                    <span className="flex size-5 shrink-0 items-center justify-center rounded-full bg-primary text-primary-foreground">
                      <Check className="size-3" aria-hidden="true" />
                    </span>
                  )}
                </button>
              )
            })}
          </div>
        </div>
      )}

      {/* Câu gợi ý mức tiết kiệm cố định cho Khách (không có form số lượng/kg) */}
      <div className="flex items-start gap-3 rounded-xl border border-primary/25 bg-primary-light/45 p-4">
        <span
          className="flex size-9 shrink-0 items-center justify-center rounded-xl bg-primary text-primary-foreground"
          aria-hidden="true"
        >
          <Lightbulb className="size-4" />
        </span>
        <div className="space-y-1">
          <p className="text-sm font-semibold leading-relaxed text-foreground">
            {activeCategory
              ? activeCategory.guestSavingsExample
              : 'Đăng nhập để lưu lịch sử và kiểm soát tiền tiết kiệm ve chai của bạn ngay.'}
          </p>
          <p className="text-xs text-muted-foreground">
            Kết quả này được giữ tạm trong phiên tab hiện tại và sẽ tự xóa khi đóng tab trình duyệt.
          </p>
        </div>
      </div>

      <div className="flex flex-wrap items-center gap-2.5">
        <Link
          to="/account"
          className={cn(buttonVariants({ variant: 'default' }), 'flex-1')}
        >
          <span>Đăng nhập ngay</span>
          <ArrowRight className="size-4" aria-hidden="true" />
        </Link>

        <Button type="button" variant="outline" onClick={onResetScan}>
          <RotateCcw className="size-4" aria-hidden="true" />
          <span>Quét mới</span>
        </Button>
      </div>
    </section>
  )
}
