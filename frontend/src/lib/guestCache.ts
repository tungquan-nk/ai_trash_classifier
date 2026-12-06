import type { PredictionResponse } from '@/lib/api'

export const GUEST_LATEST_SCAN_KEY = 'ecosort_guest_latest_scan'

export type ScanSourceTab = 'camera' | 'upload'

export interface GuestScanSnapshot {
  sourceTab: ScanSourceTab
  prediction: PredictionResponse
  selectedIndex: number
  scannedAt: string
}

function isValidPredictionPayload(raw: unknown): raw is PredictionResponse {
  if (typeof raw !== 'object' || raw === null) return false
  const obj = raw as Record<string, unknown>
  if (typeof obj.filename !== 'string' || !Array.isArray(obj.predictions)) return false
  if (obj.predictions.length === 0) return false
  return obj.predictions.every((item) => {
    if (typeof item !== 'object' || item === null) return false
    const p = item as Record<string, unknown>
    return (
      typeof p.label === 'string' &&
      p.label.length > 0 &&
      typeof p.confidence === 'number' &&
      Number.isFinite(p.confidence) &&
      p.confidence >= 0 &&
      p.confidence <= 1
    )
  })
}

function isValidGuestScanSnapshot(raw: unknown): raw is GuestScanSnapshot {
  if (typeof raw !== 'object' || raw === null) return false
  const record = raw as Record<string, unknown>
  if (record.sourceTab !== 'camera' && record.sourceTab !== 'upload') return false
  if (!isValidPredictionPayload(record.prediction)) return false
  const candidateCount = Math.min(3, record.prediction.predictions.length)
  return (
    typeof record.selectedIndex === 'number' &&
    Number.isInteger(record.selectedIndex) &&
    record.selectedIndex >= 0 &&
    record.selectedIndex < candidateCount &&
    typeof record.scannedAt === 'string' &&
    record.scannedAt.length > 0
  )
}

/**
 * Read the Guest scan result stored in sessionStorage (survives in-app route switches,
 * automatically cleared when the browser tab/window closes).
 */
export function readGuestScan(): GuestScanSnapshot | null {
  try {
    const serialized = window.sessionStorage.getItem(GUEST_LATEST_SCAN_KEY)
    if (!serialized) return null
    const parsed: unknown = JSON.parse(serialized)
    if (!isValidGuestScanSnapshot(parsed)) {
      window.sessionStorage.removeItem(GUEST_LATEST_SCAN_KEY)
      return null
    }
    return parsed
  } catch {
    return null
  }
}

/**
 * Save the latest Guest scan result to sessionStorage (no sync when logging in).
 */
export function saveGuestScan(snapshot: GuestScanSnapshot): boolean {
  try {
    window.sessionStorage.setItem(GUEST_LATEST_SCAN_KEY, JSON.stringify(snapshot))
    return true
  } catch {
    return false
  }
}

export function clearGuestScan(): void {
  try {
    window.sessionStorage.removeItem(GUEST_LATEST_SCAN_KEY)
  } catch {
    // Ignore storage errors in restricted environments
  }
}
