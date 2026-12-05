import * as React from 'react'
import {
  AlertTriangle,
  BookmarkCheck,
  Check,
  Loader2,
  Recycle,
  RotateCcw,
  Sparkles,
  Trash2,
} from 'lucide-react'
import { Badge } from '@/components/ui/badge'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '@/components/ui/select'
import type { PredictionResponse } from '@/lib/api'
import { cn } from '@/lib/utils'
import {
  calculateEstimatedValue,
  formatConfidencePercent,
  formatVnd,
  isWasteLabel,
  LOW_CONFIDENCE_THRESHOLD,
  MAX_QUANTITY,
  WASTE_CATALOG,
  type QuantityUnit,
  type WasteLabel,
} from '@/lib/wasteCatalog'

const MAX_FILENAME_LENGTH = 255

function clampFilename(filename: string | null | undefined): string | null {
  if (!filename) return null
  const trimmed = filename.trim()
  if (!trimmed) return null
  if (trimmed.length <= MAX_FILENAME_LENGTH) return trimmed

  const dotIdx = trimmed.lastIndexOf('.')
  if (dotIdx > 0 && trimmed.length - dotIdx <= 20) {
    const ext = trimmed.slice(dotIdx)
    return `${trimmed.slice(0, MAX_FILENAME_LENGTH - ext.length)}${ext}`
  }
  return trimmed.slice(0, MAX_FILENAME_LENGTH)
}

export interface SaveSessionFormData {
  label: WasteLabel
  confidence: number
  quantity: number
  unit: QuantityUnit
  estimatedValue: number
  filename: string | null
  note: string | null
}

interface ScanResultAndSaveCardProps {
  prediction: PredictionResponse
  isAuthenticated: boolean
  isSaving: boolean
  saveError: string | null
  onSave: (data: SaveSessionFormData) => Promise<boolean>
  onResetScan: () => void
}

export function ScanResultAndSaveCard({
  prediction,
  isAuthenticated,
  isSaving,
  saveError,
  onSave,
  onResetScan,
}: ScanResultAndSaveCardProps) {
  const candidates = prediction.predictions.slice(0, 3)
  const topCandidate = candidates[0]
  const isLowConfidence = topCandidate.confidence < LOW_CONFIDENCE_THRESHOLD
  const topLabelIsUnknown = !isWasteLabel(topCandidate.label)

  const [selectedIndex, setSelectedIndex] = React.useState(0)
  const activeCandidate = candidates[selectedIndex] ?? topCandidate
  const activeCategory = isWasteLabel(activeCandidate.label)
    ? WASTE_CATALOG[activeCandidate.label]
    : null
  const activeIsKnown = activeCategory !== null

  const [unit, setUnit] = React.useState<QuantityUnit>(() =>
    activeCategory ? activeCategory.defaultUnit : 'item',
  )
  const [quantityText, setQuantityText] = React.useState('1')
  const [note, setNote] = React.useState('')
  const [validationError, setValidationError] = React.useState<string | null>(null)
  const [savedSignature, setSavedSignature] = React.useState<string | null>(null)

  const parsedQuantity = Number(quantityText)
  const isQuantityValid =
    quantityText.trim().length > 0 &&
    Number.isFinite(parsedQuantity) &&
    parsedQuantity <= MAX_QUANTITY &&
    (unit === 'kg'
      ? parsedQuantity >= 0.1
      : parsedQuantity >= 1 && Number.isInteger(parsedQuantity))

  const quantityHint = React.useMemo(() => {
    if (!activeCategory || isQuantityValid) return null
    if (quantityText.trim().length === 0 || !Number.isFinite(parsedQuantity) || parsedQuantity <= 0) {
      return 'Nhập giá trị lớn hơn 0 để ước tính tiền tiết kiệm'
    }
    if (parsedQuantity > MAX_QUANTITY) {
      return 'Vượt quá giới hạn tối đa 1.000.000'
    }
    if (unit === 'item' && (!Number.isInteger(parsedQuantity) || parsedQuantity < 1)) {
      return 'Đơn vị cái/chai/lon yêu cầu số nguyên từ 1 trở lên'
    }
    if (unit === 'kg' && parsedQuantity < 0.1) {
      return 'Khối lượng tối thiểu là 0,1 kg'
    }
    return null
  }, [activeCategory, isQuantityValid, parsedQuantity, quantityText, unit])

  const currentFormSignature = JSON.stringify({
    selectedIndex,
    quantityText: quantityText.trim(),
    unit,
    note: note.trim(),
  })
  const isAlreadySaved = savedSignature !== null && savedSignature === currentFormSignature

  const estimatedValue =
    activeCategory && isQuantityValid
      ? calculateEstimatedValue(activeCategory.key, parsedQuantity, unit)
      : 0

  const unitPrice = activeCategory ? activeCategory.unitPrices[unit] : 0
  const itemUnitDisplay = activeCategory ? activeCategory.itemUnitLabel : 'Cái / Chai / Lon'
  const selectItems = React.useMemo(
    () => ({
      item: itemUnitDisplay,
      kg: 'Kilogram (kg)',
    }),
    [itemUnitDisplay],
  )

  const handleSelectCandidate = (index: number) => {
    const chosen = candidates[index]
    if (!chosen) return
    setSelectedIndex(index)
    setValidationError(null)
    if (isWasteLabel(chosen.label)) {
      const nextUnit = WASTE_CATALOG[chosen.label].defaultUnit
      setUnit(nextUnit)
      if (nextUnit === 'item') {
        const current = Number(quantityText)
        if (!Number.isInteger(current) || current < 1) {
          setQuantityText('1')
        }
      }
    }
  }

  const handleUnitChange = (nextValue: string | null) => {
    if (nextValue !== 'item' && nextValue !== 'kg') return
    setUnit(nextValue)
    setValidationError(null)
    if (nextValue === 'item') {
      const current = Number(quantityText)
      if (!Number.isInteger(current) || current < 1) {
        setQuantityText('1')
      }
    } else if (nextValue === 'kg') {
      const current = Number(quantityText)
      if (!Number.isFinite(current) || current < 0.1) {
        setQuantityText('0.5')
      }
    }
  }

  const handleSubmit = async (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault()
    if (!activeCategory) {
      setValidationError('Nhãn AI trả về chưa được hỗ trợ, không thể lưu phiên này.')
      return
    }
    if (!Number.isFinite(parsedQuantity) || parsedQuantity <= 0) {
      setValidationError('Vui lòng nhập số lượng hoặc khối lượng lớn hơn 0.')
      return
    }
    if (parsedQuantity > MAX_QUANTITY) {
      setValidationError('Giá trị nhập vào vượt quá giới hạn cho phép (tối đa 1.000.000).')
      return
    }
    if (unit === 'item' && (!Number.isInteger(parsedQuantity) || parsedQuantity < 1)) {
      setValidationError('Số lượng theo cái/chai/lon phải là số nguyên từ 1 trở lên.')
      return
    }
    if (unit === 'kg' && parsedQuantity < 0.1) {
      setValidationError('Khối lượng tối thiểu là 0,1 kg.')
      return
    }

    setValidationError(null)
    const trimmedNote = note.trim()
    const saved = await onSave({
      label: activeCategory.key,
      confidence: Math.max(0, Math.min(1, activeCandidate.confidence)),
      quantity: parsedQuantity,
      unit,
      estimatedValue,
      filename: clampFilename(prediction.filename),
      note: trimmedNote.length > 0 ? trimmedNote : null,
    })
    if (saved) {
      setSavedSignature(currentFormSignature)
    }
  }

  const showCandidatePicker = (isLowConfidence || topLabelIsUnknown) && candidates.length > 1
  const confidencePercent = Math.round(Math.max(0, Math.min(1, activeCandidate.confidence)) * 100)

  return (
    <section
      aria-label="Kết quả nhận diện AI và lưu phiên"
      className="space-y-5 rounded-2xl border border-primary/25 bg-card p-5 shadow-xs"
    >
      {/* Header kết quả AI */}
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

      {/* Top 2–3 gợi ý khi confidence < 70% hoặc top-1 là nhãn lạ */}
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
                Chọn 1 trong {candidates.length} gợi ý hàng đầu từ mô hình trước khi lưu:
              </p>
            </div>
          </div>

          <div role="radiogroup" aria-label="Chọn nhãn gợi ý từ AI" className="grid grid-cols-1 gap-2 sm:grid-cols-3">
            {candidates.map((item, idx) => {
              const info = isWasteLabel(item.label) ? WASTE_CATALOG[item.label] : null
              const isSelected = idx === selectedIndex
              return (
                <button
                  key={`${item.label}-${idx}`}
                  type="button"
                  role="radio"
                  aria-checked={isSelected}
                  onClick={() => handleSelectCandidate(idx)}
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

      {/* Biểu mẫu Số lượng / Khối lượng & Lưu */}
      <form onSubmit={handleSubmit} className="space-y-4 border-t border-border pt-4" noValidate>
        <div className="grid grid-cols-1 gap-3 sm:grid-cols-12">
          <div className="space-y-1.5 sm:col-span-5">
            <label htmlFor="scan-quantity" className="text-xs font-semibold text-foreground">
              {unit === 'kg' ? 'Khối lượng (kg)' : 'Số lượng'}
            </label>
            <Input
              id="scan-quantity"
              type="number"
              inputMode="decimal"
              min={unit === 'kg' ? '0.1' : '1'}
              max={String(MAX_QUANTITY)}
              step={unit === 'kg' ? '0.1' : '1'}
              value={quantityText}
              onChange={(event) => {
                setQuantityText(event.target.value)
                setValidationError(null)
              }}
              aria-invalid={Boolean(validationError)}
              disabled={!activeIsKnown || isSaving}
              placeholder={unit === 'kg' ? '0.5' : '1'}
            />
          </div>

          <div className="space-y-1.5 sm:col-span-7">
            <label htmlFor="scan-unit-trigger" className="text-xs font-semibold text-foreground">
              Đơn vị tính
            </label>
            <Select
              value={unit}
              items={selectItems}
              onValueChange={handleUnitChange}
              disabled={!activeIsKnown || isSaving}
            >
              <SelectTrigger id="scan-unit-trigger" className="w-full">
                <SelectValue />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="item">{itemUnitDisplay}</SelectItem>
                <SelectItem value="kg">Kilogram (kg)</SelectItem>
              </SelectContent>
            </Select>
          </div>
        </div>

        <div className="space-y-1.5">
          <label htmlFor="scan-note" className="text-xs font-semibold text-foreground">
            Ghi chú <span className="font-normal text-muted-foreground">(tùy chọn)</span>
          </label>
          <Input
            id="scan-note"
            type="text"
            maxLength={500}
            value={note}
            onChange={(event) => setNote(event.target.value)}
            disabled={!activeIsKnown || isSaving}
            placeholder="Ví dụ: Chai nước suối 500ml, vỏ lon nước ngọt..."
          />
        </div>

        {/* Tiền tiết kiệm dự kiến real-time */}
        <div
          aria-live="polite"
          className="flex flex-wrap items-center justify-between gap-3 rounded-xl border border-primary/25 bg-primary-light/45 px-4 py-3"
        >
          <div className="space-y-0.5">
            <p className="text-xs font-semibold text-primary-dark">Tiền tiết kiệm dự kiến</p>
            <p
              className={cn(
                'text-[11px]',
                quantityHint ? 'font-medium text-warning-foreground' : 'text-muted-foreground',
              )}
            >
              {quantityHint
                ? quantityHint
                : activeCategory
                  ? activeCategory.recyclable
                    ? `Đơn giá tham chiếu: ${formatVnd(unitPrice)} / ${unit === 'kg' ? 'kg' : activeCategory.itemUnitShort}`
                    : 'Rác không tái chế — không tính tiền ve chai'
                  : 'Chọn nhãn hợp lệ để tính giá trị'}
            </p>
          </div>
          <p className="text-xl font-extrabold tracking-tight text-primary-dark">
            {quantityHint ? '-- đ' : formatVnd(estimatedValue)}
          </p>
        </div>

        {(validationError || saveError) && (
          <div
            role="alert"
            className="rounded-xl border border-destructive/35 bg-destructive/5 px-3.5 py-2.5 text-xs font-medium text-destructive"
          >
            {validationError ?? saveError}
          </div>
        )}

        <div className="flex flex-wrap items-center gap-2.5">
          <Button
            type="submit"
            variant="default"
            className="flex-1"
            disabled={!activeIsKnown || isSaving || isAlreadySaved}
          >
            {isSaving ? (
              <Loader2 className="size-4 animate-spin" aria-hidden="true" />
            ) : isAlreadySaved ? (
              <Check className="size-4" aria-hidden="true" />
            ) : (
              <BookmarkCheck className="size-4" aria-hidden="true" />
            )}
            <span>
              {isSaving
                ? 'Đang lưu...'
                : isAlreadySaved
                  ? 'Đã lưu phiên này'
                  : isAuthenticated
                    ? 'Lưu vào lịch sử tài khoản'
                    : 'Lưu phiên gần nhất (Khách)'}
            </span>
          </Button>

          <Button type="button" variant="outline" onClick={onResetScan} disabled={isSaving}>
            <RotateCcw className="size-4" aria-hidden="true" />
            <span>Quét mới</span>
          </Button>
        </div>
      </form>
    </section>
  )
}
