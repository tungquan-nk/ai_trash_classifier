export const VALID_WASTE_LABELS = [
  'plastic',
  'metal',
  'cardboard',
  'paper',
  'glass',
  'clothes',
  'shoes',
  'battery',
  'biological',
  'trash',
] as const

export type WasteLabel = (typeof VALID_WASTE_LABELS)[number]

export type QuantityUnit = 'item' | 'kg'

export type WasteDisposalKind =
  | 'recyclable'
  | 'collectible'
  | 'hazardous'
  | 'organic'
  | 'trash'

export const LOW_CONFIDENCE_THRESHOLD = 0.7
export const MAX_QUANTITY = 1_000_000

export interface WasteCategoryInfo {
  key: WasteLabel
  nameVi: string
  recyclable: boolean
  disposalKind: WasteDisposalKind
  statusLabel: string
  statusBadgeClassName: string
  defaultUnit: QuantityUnit
  /** Display label for the 'item' unit in Select / summary */
  itemUnitLabel: string
  /** Singular noun for pricing hints (e.g. 'chai', 'lon') */
  itemUnitShort: string
  /** Reference VND pricing aligned with backend/app/core/pricing.py & backend/API_CONTRACT.md */
  unitPrices: Record<QuantityUnit, number>
  badgeClassName: string
  accentDotClassName: string
  disposalTip: string
  nonRecyclablePriceHint?: string
  /** Fixed V1 example savings message shown to Guest users without quantity input */
  guestSavingsExample: string
}

export const WASTE_CATALOG: Record<WasteLabel, WasteCategoryInfo> = {
  plastic: {
    key: 'plastic',
    nameVi: 'Nhựa',
    recyclable: true,
    disposalKind: 'recyclable',
    statusLabel: 'Có thể tái chế',
    statusBadgeClassName: 'border-primary/35 bg-primary-light text-primary-dark',
    defaultUnit: 'item',
    itemUnitLabel: 'Chai / Cái',
    itemUnitShort: 'chai',
    unitPrices: { item: 500, kg: 8000 },
    badgeClassName: 'bg-teal-50 text-teal-800 border-teal-200',
    accentDotClassName: 'bg-teal-500',
    disposalTip: 'Đổ hết nước, bóp dẹp chai và bỏ vào thùng rác tái chế nhựa.',
    guestSavingsExample:
      'Nếu tiết kiệm 1 kg nhựa, bạn có thể tiết kiệm đến 8.000 đ. Đăng nhập để kiểm soát tiền tiết kiệm ngay.',
  },
  metal: {
    key: 'metal',
    nameVi: 'Kim loại',
    recyclable: true,
    disposalKind: 'recyclable',
    statusLabel: 'Có thể tái chế',
    statusBadgeClassName: 'border-primary/35 bg-primary-light text-primary-dark',
    defaultUnit: 'item',
    itemUnitLabel: 'Lon / Cái',
    itemUnitShort: 'lon',
    unitPrices: { item: 1200, kg: 22000 },
    badgeClassName: 'bg-indigo-50 text-indigo-800 border-indigo-200',
    accentDotClassName: 'bg-indigo-500',
    disposalTip: 'Tráng sạch vỏ lon, đập dẹp gọn để bán ve chai được giá hơn.',
    guestSavingsExample:
      'Nếu tiết kiệm 1 kg kim loại, bạn có thể tiết kiệm đến 22.000 đ. Đăng nhập để kiểm soát tiền tiết kiệm ngay.',
  },
  cardboard: {
    key: 'cardboard',
    nameVi: 'Bìa carton',
    recyclable: true,
    disposalKind: 'recyclable',
    statusLabel: 'Có thể tái chế',
    statusBadgeClassName: 'border-primary/35 bg-primary-light text-primary-dark',
    defaultUnit: 'kg',
    itemUnitLabel: 'Thùng / Cái',
    itemUnitShort: 'thùng',
    unitPrices: { item: 1000, kg: 3500 },
    badgeClassName: 'bg-amber-50 text-amber-800 border-amber-200',
    accentDotClassName: 'bg-amber-500',
    disposalTip: 'Gấp phẳng, giữ khô ráo và tách băng keo trước khi gom bán.',
    guestSavingsExample:
      'Nếu tiết kiệm 1 kg bìa carton, bạn có thể tiết kiệm đến 3.500 đ. Đăng nhập để kiểm soát tiền tiết kiệm ngay.',
  },
  paper: {
    key: 'paper',
    nameVi: 'Giấy',
    recyclable: true,
    disposalKind: 'recyclable',
    statusLabel: 'Có thể tái chế',
    statusBadgeClassName: 'border-primary/35 bg-primary-light text-primary-dark',
    defaultUnit: 'kg',
    itemUnitLabel: 'Xấp / Cái',
    itemUnitShort: 'xấp',
    unitPrices: { item: 500, kg: 3000 },
    badgeClassName: 'bg-emerald-50 text-emerald-800 border-emerald-200',
    accentDotClassName: 'bg-emerald-500',
    disposalTip: 'Giữ giấy sạch, khô ráo và không dính dầu mỡ để tái chế hiệu quả.',
    guestSavingsExample:
      'Nếu tiết kiệm 1 kg giấy, bạn có thể tiết kiệm đến 3.000 đ. Đăng nhập để kiểm soát tiền tiết kiệm ngay.',
  },
  glass: {
    key: 'glass',
    nameVi: 'Thủy tinh',
    recyclable: true,
    disposalKind: 'recyclable',
    statusLabel: 'Có thể tái chế',
    statusBadgeClassName: 'border-primary/35 bg-primary-light text-primary-dark',
    defaultUnit: 'item',
    itemUnitLabel: 'Chai / Cái',
    itemUnitShort: 'chai',
    unitPrices: { item: 1000, kg: 2000 },
    badgeClassName: 'bg-sky-50 text-sky-800 border-sky-200',
    accentDotClassName: 'bg-sky-500',
    disposalTip: 'Rửa sơ chai lọ, để nguyên vẹn và bọc cẩn thận tránh vỡ.',
    guestSavingsExample:
      'Nếu tiết kiệm 1 kg thủy tinh, bạn có thể tiết kiệm đến 2.000 đ. Đăng nhập để kiểm soát tiền tiết kiệm ngay.',
  },
  clothes: {
    key: 'clothes',
    nameVi: 'Quần áo',
    recyclable: true,
    disposalKind: 'collectible',
    statusLabel: 'Tái chế / Thu gom',
    statusBadgeClassName: 'border-primary/35 bg-primary-light text-primary-dark',
    defaultUnit: 'kg',
    itemUnitLabel: 'Bộ / Cái',
    itemUnitShort: 'cái',
    unitPrices: { item: 2000, kg: 5000 },
    badgeClassName: 'bg-violet-50 text-violet-800 border-violet-200',
    accentDotClassName: 'bg-violet-500',
    disposalTip:
      'Giặt sạch, gấp gọn quần áo còn dùng được để quyên góp hoặc đưa tới điểm thu gom tái chế dệt may.',
    guestSavingsExample:
      'Nếu tiết kiệm 1 kg quần áo cũ, bạn có thể tiết kiệm hoặc quy đổi giá trị đến 5.000 đ. Đăng nhập để theo dõi ngay.',
  },
  shoes: {
    key: 'shoes',
    nameVi: 'Giày dép',
    recyclable: true,
    disposalKind: 'collectible',
    statusLabel: 'Tái chế / Thu gom',
    statusBadgeClassName: 'border-primary/35 bg-primary-light text-primary-dark',
    defaultUnit: 'item',
    itemUnitLabel: 'Đôi / Cái',
    itemUnitShort: 'đôi',
    unitPrices: { item: 3000, kg: 4000 },
    badgeClassName: 'bg-rose-50 text-rose-800 border-rose-200',
    accentDotClassName: 'bg-rose-500',
    disposalTip:
      'Làm sạch sơ, buộc thành đôi và gửi tới điểm thu gom tái chế giày dép hoặc chương trình thiện nguyện.',
    guestSavingsExample:
      'Nếu tiết kiệm 1 đôi giày dép cũ, bạn có thể tiết kiệm giá trị tham khảo đến 3.000 đ. Đăng nhập để theo dõi ngay.',
  },
  battery: {
    key: 'battery',
    nameVi: 'Pin (Nguy hại)',
    recyclable: false,
    disposalKind: 'hazardous',
    statusLabel: 'Rác nguy hại',
    statusBadgeClassName: 'border-orange-300 bg-orange-50 text-orange-800',
    defaultUnit: 'item',
    itemUnitLabel: 'Viên / Cái',
    itemUnitShort: 'viên',
    unitPrices: { item: 0, kg: 0 },
    badgeClassName: 'bg-orange-50 text-orange-800 border-orange-300',
    accentDotClassName: 'bg-orange-600',
    disposalTip:
      'KHÔNG bỏ chung thùng rác sinh hoạt hoặc đốt. Dán kín 2 đầu cực pin và mang tới điểm thu gom pin/rác thải nguy hại gần nhất.',
    nonRecyclablePriceHint: 'Rác nguy hại — cần thu gom riêng (0 đ, không bán ve chai)',
    guestSavingsExample:
      'Pin chứa hóa chất nguy hại (0 đ bán ve chai) — tuyệt đối không bỏ chung rác sinh hoạt, hãy mang tới điểm thu gom pin. Đăng nhập để lưu lịch sử xử lý.',
  },
  biological: {
    key: 'biological',
    nameVi: 'Rác hữu cơ',
    recyclable: false,
    disposalKind: 'organic',
    statusLabel: 'Rác hữu cơ',
    statusBadgeClassName: 'border-lime-300 bg-lime-50 text-lime-800',
    defaultUnit: 'kg',
    itemUnitLabel: 'Phần / Cái',
    itemUnitShort: 'phần',
    unitPrices: { item: 0, kg: 0 },
    badgeClassName: 'bg-lime-50 text-lime-800 border-lime-300',
    accentDotClassName: 'bg-lime-600',
    disposalTip:
      'Để ráo nước, tách khỏi bao bì nhựa rồi bỏ vào thùng rác hữu cơ hoặc ủ làm phân compost tại nhà.',
    nonRecyclablePriceHint: 'Rác hữu cơ — nên ủ phân hoặc bỏ thùng hữu cơ (0 đ)',
    guestSavingsExample:
      'Rác hữu cơ không bán ve chai (0 đ), hãy tách bao bì và ủ phân hoặc bỏ thùng rác hữu cơ. Đăng nhập để theo dõi phân loại hàng ngày.',
  },
  trash: {
    key: 'trash',
    nameVi: 'Rác thải không tái chế',
    recyclable: false,
    disposalKind: 'trash',
    statusLabel: 'Không tái chế',
    statusBadgeClassName: 'border-destructive/30 bg-destructive/10 text-destructive',
    defaultUnit: 'item',
    itemUnitLabel: 'Món / Cái',
    itemUnitShort: 'món',
    unitPrices: { item: 0, kg: 0 },
    badgeClassName: 'bg-red-50 text-red-700 border-red-200',
    accentDotClassName: 'bg-red-500',
    disposalTip: 'Rác không tái chế (0đ) — vui lòng bỏ vào thùng rác sinh hoạt thông thường.',
    nonRecyclablePriceHint: 'Rác không tái chế — không tính tiền ve chai',
    guestSavingsExample:
      'Rác thải này không thể bán ve chai (0 đ), hãy bỏ vào thùng rác sinh hoạt. Đăng nhập để theo dõi lịch sử phân loại rác của bạn ngay.',
  },
}

export const WASTE_LIST: readonly WasteCategoryInfo[] = VALID_WASTE_LABELS.map(
  (label) => WASTE_CATALOG[label],
)

export function isWasteLabel(value: string): value is WasteLabel {
  return Object.prototype.hasOwnProperty.call(WASTE_CATALOG, value)
}

export function isQuantityUnit(value: string): value is QuantityUnit {
  return value === 'item' || value === 'kg'
}

/**
 * Compute canonical VND estimated savings matching backend ROUND_HALF_UP arithmetic.
 */
export function calculateEstimatedValue(
  label: WasteLabel,
  quantity: number,
  unit: QuantityUnit,
): number {
  if (!Number.isFinite(quantity) || quantity <= 0 || quantity > MAX_QUANTITY) {
    return 0
  }
  const unitPrice = WASTE_CATALOG[label].unitPrices[unit]
  const normalized = Number((quantity * unitPrice).toFixed(6))
  return Math.round(normalized)
}

const vndFormatter = new Intl.NumberFormat('vi-VN')
const numberFormatter = new Intl.NumberFormat('vi-VN', {
  maximumFractionDigits: 2,
})

export function formatVnd(amount: number): string {
  const safeAmount = Number.isFinite(amount) ? Math.max(0, Math.round(amount)) : 0
  return `${vndFormatter.format(safeAmount)} đ`
}

export function formatQuantity(quantity: number, unit: QuantityUnit, label?: WasteLabel): string {
  const formattedQty = numberFormatter.format(quantity)
  if (unit === 'kg') {
    return `${formattedQty} kg`
  }
  const unitWord = label ? WASTE_CATALOG[label].itemUnitShort : 'cái'
  return `${formattedQty} ${unitWord}`
}

export function formatConfidencePercent(confidence: number): string {
  const clamped = Math.max(0, Math.min(1, Number.isFinite(confidence) ? confidence : 0))
  return `${(clamped * 100).toFixed(1)}%`
}
