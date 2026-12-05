import {
  isQuantityUnit,
  isWasteLabel,
  MAX_QUANTITY,
  type QuantityUnit,
  type WasteLabel,
} from '@/lib/wasteCatalog'

export const GUEST_LATEST_SESSION_KEY = 'ecosort_guest_latest_session'

export interface GuestSessionRecord {
  id: string
  label: WasteLabel
  confidence: number
  quantity: number
  unit: QuantityUnit
  estimated_value: number
  recyclable: boolean
  filename: string | null
  note: string | null
  created_at: string
}

function isValidGuestRecord(raw: unknown): raw is GuestSessionRecord {
  if (typeof raw !== 'object' || raw === null) return false
  const record = raw as Record<string, unknown>

  return (
    typeof record.id === 'string' &&
    record.id.length > 0 &&
    typeof record.label === 'string' &&
    isWasteLabel(record.label) &&
    typeof record.confidence === 'number' &&
    Number.isFinite(record.confidence) &&
    record.confidence >= 0 &&
    record.confidence <= 1 &&
    typeof record.quantity === 'number' &&
    Number.isFinite(record.quantity) &&
    record.quantity > 0 &&
    record.quantity <= MAX_QUANTITY &&
    typeof record.unit === 'string' &&
    isQuantityUnit(record.unit) &&
    typeof record.estimated_value === 'number' &&
    Number.isFinite(record.estimated_value) &&
    record.estimated_value >= 0 &&
    typeof record.recyclable === 'boolean' &&
    (record.filename === null || typeof record.filename === 'string') &&
    (record.note === null || typeof record.note === 'string') &&
    typeof record.created_at === 'string' &&
    record.created_at.length > 0
  )
}

/**
 * Read the single latest Guest classification session from localStorage.
 * Returns null if missing, unreadable, or malformed.
 */
export function readGuestSession(): GuestSessionRecord | null {
  try {
    const serialized = window.localStorage.getItem(GUEST_LATEST_SESSION_KEY)
    if (!serialized) return null
    const parsed: unknown = JSON.parse(serialized)
    if (!isValidGuestRecord(parsed)) {
      window.localStorage.removeItem(GUEST_LATEST_SESSION_KEY)
      return null
    }
    return parsed
  } catch {
    return null
  }
}

/**
 * Overwrite strictly 1 latest Guest session in localStorage (no list / no sync on login).
 */
export function saveGuestSession(record: GuestSessionRecord): boolean {
  try {
    window.localStorage.setItem(GUEST_LATEST_SESSION_KEY, JSON.stringify(record))
    return true
  } catch {
    return false
  }
}

export function clearGuestSession(): void {
  try {
    window.localStorage.removeItem(GUEST_LATEST_SESSION_KEY)
  } catch {
    // Ignore storage errors in restricted environments
  }
}
