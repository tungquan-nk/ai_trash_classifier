import type { QuantityUnit, WasteLabel } from '@/lib/wasteCatalog'

export const MAX_UPLOAD_BYTES = 10 * 1024 * 1024 // 10 MiB (backend default)
const PREDICT_TIMEOUT_MS = 30_000
const DEFAULT_TIMEOUT_MS = 15_000

export interface PredictionItem {
  label: string
  confidence: number
}

export interface PredictionResponse {
  filename: string
  predictions: PredictionItem[]
}

export interface AuthUser {
  id: number
  email: string
  full_name: string
  created_at: string
}

export interface AuthTokenResponse {
  access_token: string
  token_type: string
  user: AuthUser
}

export interface LoginPayload {
  email: string
  password: string
}

export interface RegisterPayload {
  email: string
  password: string
  full_name?: string
}

export interface HistoryCreatePayload {
  label: WasteLabel
  confidence: number
  quantity: number
  unit: QuantityUnit
  estimated_value?: number
  filename?: string | null
  note?: string | null
}

export interface HistoryItem {
  id: number
  user_id: number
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

export interface HistoryListResponse {
  items: HistoryItem[]
  total: number
  page: number
  page_size: number
  total_pages: number
}

export type HistoryPeriod = 'week' | 'month' | 'year' | 'all'

export interface ScrapBasketItem {
  label: WasteLabel
  session_count: number
  total_items: number
  total_kg: number
  total_estimated_value: number
}

export interface DailySeriesPoint {
  date: string
  estimated_value: number
  sessions: number
}

export interface HistorySummaryResponse {
  period: HistoryPeriod
  total_estimated_value: number
  total_sessions: number
  recyclable_sessions: number
  recyclable_rate: number
  total_items: number
  total_kg: number
  scrap_basket: ScrapBasketItem[]
  daily_series: DailySeriesPoint[]
}

export interface HistoryQueryParams {
  period?: HistoryPeriod
  waste_type?: WasteLabel | null
  search?: string
  page?: number
  page_size?: number
}

export interface HistorySummaryParams {
  period?: HistoryPeriod
  waste_type?: WasteLabel | null
  search?: string
  tz_offset_minutes?: number
}

export class ApiError extends Error {
  readonly status: number
  readonly detail: string
  readonly userMessage: string
  readonly isNetworkError: boolean
  readonly isTimeout: boolean

  constructor(options: {
    status: number
    detail: string
    userMessage: string
    isNetworkError?: boolean
    isTimeout?: boolean
  }) {
    super(options.userMessage)
    this.name = 'ApiError'
    this.status = options.status
    this.detail = options.detail
    this.userMessage = options.userMessage
    this.isNetworkError = options.isNetworkError ?? false
    this.isTimeout = options.isTimeout ?? false
  }
}

async function extractErrorDetail(response: Response): Promise<string> {
  try {
    const data: unknown = await response.json()
    if (
      typeof data === 'object' &&
      data !== null &&
      'detail' in data &&
      typeof (data as { detail: unknown }).detail === 'string'
    ) {
      return (data as { detail: string }).detail
    }
  } catch {
    // Non-JSON response body (e.g. proxy HTML error page)
  }
  return response.statusText || `HTTP ${response.status}`
}

function mapPredictErrorMessage(status: number, detail: string): string {
  if (status === 400) {
    if (detail.toLowerCase().includes('empty')) {
      return 'Tệp ảnh đang rỗng (0 byte). Vui lòng chọn một tệp ảnh hợp lệ.'
    }
    return 'Tệp tải lên không phải là ảnh hợp lệ. Vui lòng chọn ảnh định dạng JPG, PNG hoặc WebP.'
  }
  if (status === 413) {
    if (detail.toLowerCase().includes('dimensions')) {
      return 'Độ phân giải ảnh vượt quá giới hạn cho phép. Vui lòng chọn ảnh kích thước nhỏ hơn.'
    }
    return 'Dung lượng ảnh vượt quá giới hạn 10 MB. Vui lòng chọn ảnh nhỏ hơn.'
  }
  if (status === 422) {
    return 'Dữ liệu gửi lên không đúng định dạng yêu cầu. Vui lòng thử chọn lại ảnh.'
  }
  if (status >= 500) {
    // Per backend/API_CONTRACT.md section 10: handle all 5xx (including 503) uniformly
    return 'Hệ thống phân loại AI đang gặp sự cố. Vui lòng thử lại sau ít phút.'
  }
  return `Không thể phân loại ảnh (mã lỗi ${status}). Vui lòng thử lại.`
}

function mapHistoryErrorMessage(status: number, detail: string): string {
  if (status === 401) {
    return 'Phiên đăng nhập đã hết hạn hoặc không hợp lệ. Vui lòng đăng nhập lại.'
  }
  if (status === 403) {
    return 'Bạn không có quyền thao tác trên phiên phân loại này.'
  }
  if (status === 404) {
    return 'Không tìm thấy phiên phân loại này hoặc đã bị xóa.'
  }
  if (status === 422) {
    return 'Thông tin lọc hoặc dữ liệu lịch sử không hợp lệ. Vui lòng kiểm tra lại.'
  }
  if (status >= 500) {
    return 'Máy chủ đang gặp sự cố khi xử lý lịch sử. Vui lòng thử lại sau.'
  }
  return detail || `Yêu cầu thất bại (mã lỗi ${status}).`
}

function mapAuthErrorMessage(
  status: number,
  detail: string,
  mode: 'login' | 'register',
): string {
  if (status === 401 && mode === 'login') {
    return 'Email hoặc mật khẩu không đúng. Vui lòng kiểm tra lại.'
  }
  if (status === 409 && mode === 'register') {
    return 'Email này đã được đăng ký. Vui lòng dùng email khác hoặc chuyển sang Đăng nhập.'
  }
  if (status === 400) {
    return detail && !detail.startsWith('HTTP ')
      ? detail
      : 'Yêu cầu không hợp lệ. Vui lòng kiểm tra lại thông tin.'
  }
  if (status === 422) {
    if (mode === 'register') {
      return 'Thông tin đăng ký chưa hợp lệ (kiểm tra định dạng email, họ tên tối đa 100 ký tự và mật khẩu từ 6 ký tự, tối đa 72 byte).'
    }
    return 'Email hoặc mật khẩu chưa đúng định dạng yêu cầu. Vui lòng kiểm tra lại.'
  }
  if (status >= 500) {
    return 'Hệ thống xác thực đang gặp sự cố. Vui lòng thử lại sau ít phút.'
  }
  return detail || `Xác thực thất bại (mã lỗi ${status}).`
}

async function fetchWithTimeout(
  input: RequestInfo | URL,
  init: RequestInit,
  timeoutMs: number,
  externalSignal?: AbortSignal,
): Promise<Response> {
  const controller = new AbortController()
  let timedOut = false

  const onExternalAbort = () => controller.abort(externalSignal?.reason)
  if (externalSignal) {
    if (externalSignal.aborted) {
      controller.abort(externalSignal.reason)
    } else {
      externalSignal.addEventListener('abort', onExternalAbort, { once: true })
    }
  }

  const timer = window.setTimeout(() => {
    timedOut = true
    controller.abort()
  }, timeoutMs)

  try {
    return await fetch(input, { ...init, signal: controller.signal })
  } catch (error) {
    if (timedOut) {
      throw new ApiError({
        status: 0,
        detail: 'Request timed out',
        userMessage: 'Hết thời gian chờ phản hồi từ máy chủ AI. Vui lòng thử lại.',
        isTimeout: true,
      })
    }
    if (externalSignal?.aborted) {
      throw error
    }
    throw new ApiError({
      status: 0,
      detail: error instanceof Error ? error.message : 'Network error',
      userMessage: 'Không thể kết nối tới máy chủ. Vui lòng kiểm tra mạng và trạng thái Backend.',
      isNetworkError: true,
    })
  } finally {
    window.clearTimeout(timer)
    externalSignal?.removeEventListener('abort', onExternalAbort)
  }
}

function isValidPredictionResponse(data: unknown): data is PredictionResponse {
  if (typeof data !== 'object' || data === null) return false
  const obj = data as Record<string, unknown>
  if (typeof obj.filename !== 'string' || !Array.isArray(obj.predictions)) return false
  if (obj.predictions.length === 0) return false
  return obj.predictions.every((item) => {
    if (typeof item !== 'object' || item === null) return false
    const p = item as Record<string, unknown>
    return (
      typeof p.label === 'string' &&
      p.label.length > 0 &&
      typeof p.confidence === 'number' &&
      Number.isFinite(p.confidence)
    )
  })
}

/**
 * Send an image file via multipart/form-data (field "file") to POST /api/predict.
 * Never sets Content-Type manually so the browser generates the multipart boundary.
 */
export async function predictWasteImage(
  file: File | Blob,
  filename?: string,
  signal?: AbortSignal,
): Promise<PredictionResponse> {
  const formData = new FormData()
  if (file instanceof File) {
    formData.append('file', file)
  } else {
    formData.append('file', file, filename ?? 'capture.jpg')
  }

  const response = await fetchWithTimeout(
    '/api/predict',
    {
      method: 'POST',
      body: formData,
    },
    PREDICT_TIMEOUT_MS,
    signal,
  )

  if (response.status !== 200) {
    const detail = await extractErrorDetail(response)
    throw new ApiError({
      status: response.status,
      detail,
      userMessage: mapPredictErrorMessage(response.status, detail),
    })
  }

  let data: unknown
  try {
    data = await response.json()
  } catch {
    throw new ApiError({
      status: 500,
      detail: 'Invalid JSON in prediction response',
      userMessage: 'Hệ thống phân loại AI trả về dữ liệu không hợp lệ. Vui lòng thử lại.',
    })
  }

  if (!isValidPredictionResponse(data)) {
    throw new ApiError({
      status: 500,
      detail: 'Malformed prediction response schema',
      userMessage: 'Phản hồi từ hệ thống AI không đúng cấu trúc. Vui lòng thử lại.',
    })
  }

  return data
}

async function parseJsonSafely<T>(response: Response, userMessage: string): Promise<T> {
  try {
    return (await response.json()) as T
  } catch {
    throw new ApiError({
      status: 500,
      detail: 'Invalid JSON response from server',
      userMessage,
    })
  }
}

function isValidAuthUser(data: unknown): data is AuthUser {
  if (typeof data !== 'object' || data === null) return false
  const obj = data as Record<string, unknown>
  return (
    typeof obj.id === 'number' &&
    Number.isFinite(obj.id) &&
    typeof obj.email === 'string' &&
    obj.email.length > 0 &&
    typeof obj.full_name === 'string' &&
    typeof obj.created_at === 'string'
  )
}

function isValidAuthTokenResponse(data: unknown): data is AuthTokenResponse {
  if (typeof data !== 'object' || data === null) return false
  const obj = data as Record<string, unknown>
  return (
    typeof obj.access_token === 'string' &&
    obj.access_token.length > 0 &&
    typeof obj.token_type === 'string' &&
    isValidAuthUser(obj.user)
  )
}

export async function loginUser(
  payload: LoginPayload,
  signal?: AbortSignal,
): Promise<AuthTokenResponse> {
  const response = await fetchWithTimeout(
    '/api/auth/login',
    {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        email: payload.email.trim(),
        password: payload.password,
      }),
    },
    DEFAULT_TIMEOUT_MS,
    signal,
  )

  if (response.status !== 200) {
    const detail = await extractErrorDetail(response)
    throw new ApiError({
      status: response.status,
      detail,
      userMessage: mapAuthErrorMessage(response.status, detail, 'login'),
    })
  }

  const data = await parseJsonSafely<unknown>(
    response,
    'Máy chủ trả về dữ liệu đăng nhập không hợp lệ.',
  )
  if (!isValidAuthTokenResponse(data)) {
    throw new ApiError({
      status: 500,
      detail: 'Malformed login response schema',
      userMessage: 'Phản hồi đăng nhập từ máy chủ không đúng cấu trúc.',
    })
  }
  return data
}

export async function registerUser(
  payload: RegisterPayload,
  signal?: AbortSignal,
): Promise<AuthTokenResponse> {
  const response = await fetchWithTimeout(
    '/api/auth/register',
    {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        email: payload.email.trim(),
        password: payload.password,
        full_name: payload.full_name?.trim() ?? '',
      }),
    },
    DEFAULT_TIMEOUT_MS,
    signal,
  )

  if (response.status !== 201) {
    const detail = await extractErrorDetail(response)
    throw new ApiError({
      status: response.status,
      detail,
      userMessage: mapAuthErrorMessage(response.status, detail, 'register'),
    })
  }

  const data = await parseJsonSafely<unknown>(
    response,
    'Máy chủ trả về dữ liệu đăng ký không hợp lệ.',
  )
  if (!isValidAuthTokenResponse(data)) {
    throw new ApiError({
      status: 500,
      detail: 'Malformed register response schema',
      userMessage: 'Phản hồi đăng ký từ máy chủ không đúng cấu trúc.',
    })
  }
  return data
}

export async function getCurrentUser(
  token: string,
  signal?: AbortSignal,
): Promise<AuthUser> {
  const response = await fetchWithTimeout(
    '/api/auth/me',
    {
      method: 'GET',
      headers: {
        Authorization: `Bearer ${token}`,
      },
    },
    DEFAULT_TIMEOUT_MS,
    signal,
  )

  if (response.status !== 200) {
    const detail = await extractErrorDetail(response)
    throw new ApiError({
      status: response.status,
      detail,
      userMessage:
        response.status === 401
          ? 'Phiên đăng nhập đã hết hạn.'
          : 'Không thể tải thông tin tài khoản.',
    })
  }

  const data = await parseJsonSafely<unknown>(
    response,
    'Không thể đọc thông tin tài khoản từ máy chủ.',
  )
  if (!isValidAuthUser(data)) {
    throw new ApiError({
      status: 500,
      detail: 'Malformed current user response schema',
      userMessage: 'Thông tin tài khoản trả về từ máy chủ không đúng cấu trúc.',
    })
  }
  return data
}

export async function createHistory(
  token: string,
  payload: HistoryCreatePayload,
): Promise<HistoryItem> {
  const response = await fetchWithTimeout(
    '/api/history',
    {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify(payload),
    },
    DEFAULT_TIMEOUT_MS,
  )

  if (response.status !== 201) {
    const detail = await extractErrorDetail(response)
    throw new ApiError({
      status: response.status,
      detail,
      userMessage: mapHistoryErrorMessage(response.status, detail),
    })
  }

  return parseJsonSafely<HistoryItem>(response, 'Máy chủ trả về dữ liệu không hợp lệ khi lưu lịch sử.')
}

export async function getLatestHistory(
  token: string,
  signal?: AbortSignal,
): Promise<HistoryItem | null> {
  const data = await getHistoryList(token, { page: 1, page_size: 1 }, signal)
  return Array.isArray(data.items) ? (data.items[0] ?? null) : null
}

function buildHistorySearchParams(params: {
  period?: HistoryPeriod
  waste_type?: WasteLabel | null
  search?: string
  page?: number
  page_size?: number
  tz_offset_minutes?: number
}): string {
  const query = new URLSearchParams()
  if (params.period) {
    query.set('period', params.period)
  }
  if (params.waste_type) {
    query.set('waste_type', params.waste_type)
  }
  const trimmedSearch = params.search?.trim()
  if (trimmedSearch) {
    query.set('search', trimmedSearch)
  }
  if (typeof params.page === 'number') {
    query.set('page', String(params.page))
  }
  if (typeof params.page_size === 'number') {
    query.set('page_size', String(params.page_size))
  }
  if (typeof params.tz_offset_minutes === 'number') {
    query.set('tz_offset_minutes', String(params.tz_offset_minutes))
  }
  const encoded = query.toString()
  return encoded ? `?${encoded}` : ''
}

export async function getHistoryList(
  token: string,
  params: HistoryQueryParams = {},
  signal?: AbortSignal,
): Promise<HistoryListResponse> {
  const qs = buildHistorySearchParams(params)
  const response = await fetchWithTimeout(
    `/api/history${qs}`,
    {
      method: 'GET',
      headers: {
        Authorization: `Bearer ${token}`,
      },
    },
    DEFAULT_TIMEOUT_MS,
    signal,
  )

  if (response.status !== 200) {
    const detail = await extractErrorDetail(response)
    throw new ApiError({
      status: response.status,
      detail,
      userMessage: mapHistoryErrorMessage(response.status, detail),
    })
  }

  return parseJsonSafely<HistoryListResponse>(
    response,
    'Máy chủ trả về dữ liệu lịch sử không hợp lệ.',
  )
}

export async function getHistorySummary(
  token: string,
  params: HistorySummaryParams = {},
  signal?: AbortSignal,
): Promise<HistorySummaryResponse> {
  const qs = buildHistorySearchParams(params)
  const response = await fetchWithTimeout(
    `/api/history/summary${qs}`,
    {
      method: 'GET',
      headers: {
        Authorization: `Bearer ${token}`,
      },
    },
    DEFAULT_TIMEOUT_MS,
    signal,
  )

  if (response.status !== 200) {
    const detail = await extractErrorDetail(response)
    throw new ApiError({
      status: response.status,
      detail,
      userMessage: mapHistoryErrorMessage(response.status, detail),
    })
  }

  return parseJsonSafely<HistorySummaryResponse>(
    response,
    'Máy chủ trả về dữ liệu tổng hợp không hợp lệ.',
  )
}

export async function deleteHistoryItem(
  token: string,
  historyId: number,
  signal?: AbortSignal,
): Promise<void> {
  const response = await fetchWithTimeout(
    `/api/history/${historyId}`,
    {
      method: 'DELETE',
      headers: {
        Authorization: `Bearer ${token}`,
      },
    },
    DEFAULT_TIMEOUT_MS,
    signal,
  )

  if (response.status !== 204) {
    const detail = await extractErrorDetail(response)
    throw new ApiError({
      status: response.status,
      detail,
      userMessage: mapHistoryErrorMessage(response.status, detail),
    })
  }
}
