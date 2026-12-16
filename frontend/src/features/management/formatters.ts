import type { HistoryPeriod } from '@/lib/api'
import {
  formatQuantity,
  WASTE_CATALOG,
  type WasteLabel,
} from '@/lib/wasteCatalog'

export const PERIOD_OPTIONS: readonly { value: HistoryPeriod; label: string }[] = [
  { value: 'week', label: 'Tuần' },
  { value: 'month', label: 'Tháng' },
  { value: 'year', label: 'Năm' },
  { value: 'all', label: 'Tất cả' },
]

export const WASTE_TYPE_FILTER_ITEMS: Record<'all' | WasteLabel, string> = {
  all: 'Tất cả loại rác',
  plastic: WASTE_CATALOG.plastic.nameVi,
  metal: WASTE_CATALOG.metal.nameVi,
  cardboard: WASTE_CATALOG.cardboard.nameVi,
  paper: WASTE_CATALOG.paper.nameVi,
  glass: WASTE_CATALOG.glass.nameVi,
  clothes: WASTE_CATALOG.clothes.nameVi,
  shoes: WASTE_CATALOG.shoes.nameVi,
  battery: WASTE_CATALOG.battery.nameVi,
  biological: WASTE_CATALOG.biological.nameVi,
  trash: WASTE_CATALOG.trash.nameVi,
}

const dateTimeFormatter = new Intl.DateTimeFormat('vi-VN', {
  day: '2-digit',
  month: '2-digit',
  year: 'numeric',
  hour: '2-digit',
  minute: '2-digit',
})

const numberFormatter = new Intl.NumberFormat('vi-VN', {
  maximumFractionDigits: 2,
})

export function getLocalTzOffsetMinutes(): number {
  const offset = -new Date().getTimezoneOffset()
  return Math.max(-720, Math.min(840, offset))
}

export function formatDateTimeVi(isoString: string): string {
  const date = new Date(isoString)
  if (Number.isNaN(date.getTime())) return '—'
  return dateTimeFormatter.format(date)
}

export function formatShortDayVi(yyyyMmDd: string): string {
  const parts = yyyyMmDd.split('-')
  if (parts.length !== 3) return yyyyMmDd
  return `${parts[2]}/${parts[1]}`
}

export function formatFullDayVi(yyyyMmDd: string): string {
  const parts = yyyyMmDd.split('-')
  if (parts.length !== 3) return yyyyMmDd
  return `${parts[2]}/${parts[1]}/${parts[0]}`
}

export function formatBasketQuantity(
  label: WasteLabel,
  totalItems: number,
  totalKg: number,
): string {
  const parts: string[] = []
  if (totalItems > 0) {
    parts.push(formatQuantity(totalItems, 'item', label))
  }
  if (totalKg > 0) {
    parts.push(formatQuantity(totalKg, 'kg', label))
  }
  return parts.length > 0 ? parts.join(' · ') : '0'
}

export function formatTotalsHint(totalItems: number, totalKg: number): string {
  const parts: string[] = []
  if (totalItems > 0) {
    parts.push(`${numberFormatter.format(totalItems)} món`)
  }
  if (totalKg > 0) {
    parts.push(`${numberFormatter.format(totalKg)} kg`)
  }
  return parts.length > 0 ? `Đã gom ${parts.join(' · ')}` : 'Tính theo đơn giá chuẩn từ Backend'
}

export function formatPercentRate(rate: number): string {
  const clamped = Math.max(0, Math.min(1, Number.isFinite(rate) ? rate : 0))
  const percent = clamped * 100
  return `${percent.toLocaleString('vi-VN', {
    minimumFractionDigits: percent === 0 || percent === 100 ? 0 : 1,
    maximumFractionDigits: 1,
  })}%`
}
