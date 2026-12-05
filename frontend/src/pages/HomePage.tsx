import * as React from 'react'
import { AlertCircle, Camera, RefreshCw, Upload } from 'lucide-react'
import { useNavigate } from 'react-router-dom'
import { toast } from 'sonner'
import { Badge } from '@/components/ui/badge'
import { Button } from '@/components/ui/button'
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from '@/components/ui/card'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { LiveCameraTab } from '@/features/scanner/LiveCameraTab'
import { RecentSessionCard } from '@/features/scanner/RecentSessionCard'
import {
  ScanResultAndSaveCard,
  type SaveSessionFormData,
} from '@/features/scanner/ScanResultAndSaveCard'
import { StatusBanner } from '@/features/scanner/StatusBanner'
import { UploadTab } from '@/features/scanner/UploadTab'
import {
  ApiError,
  createHistory,
  getLatestHistory,
  predictWasteImage,
  type HistoryItem,
  type PredictionResponse,
} from '@/lib/api'
import { useAuth } from '@/lib/auth-context'
import {
  readGuestSession,
  saveGuestSession,
  type GuestSessionRecord,
} from '@/lib/guestCache'
import { cn } from '@/lib/utils'
import { WASTE_CATALOG, WASTE_LIST } from '@/lib/wasteCatalog'

type ScanTab = 'upload' | 'camera'

function generateGuestId(): string {
  if (typeof crypto !== 'undefined' && typeof crypto.randomUUID === 'function') {
    return crypto.randomUUID()
  }
  return `guest-${Date.now()}`
}

export function HomePage() {
  const navigate = useNavigate()
  const { token, isAuthenticated, isLoading: isAuthLoading, clearSession } = useAuth()

  const [activeTab, setActiveTab] = React.useState<ScanTab>('upload')
  const [sourceTab, setSourceTab] = React.useState<ScanTab | null>(null)
  const [selectedFile, setSelectedFile] = React.useState<File | null>(null)
  const [previewUrl, setPreviewUrl] = React.useState<string | null>(null)

  const [isScanning, setIsScanning] = React.useState(false)
  const [prediction, setPrediction] = React.useState<PredictionResponse | null>(null)
  const [scanId, setScanId] = React.useState(0)
  const [cameraResetKey, setCameraResetKey] = React.useState(0)
  const [predictError, setPredictError] = React.useState<ApiError | null>(null)

  const [isSaving, setIsSaving] = React.useState(false)
  const [saveError, setSaveError] = React.useState<string | null>(null)

  const [guestSession, setGuestSession] = React.useState<GuestSessionRecord | null>(() =>
    readGuestSession(),
  )
  const [userHistoryState, setUserHistoryState] = React.useState<{
    token: string
    item: HistoryItem | null
    error: string | null
  } | null>(null)

  const predictAbortRef = React.useRef<AbortController | null>(null)
  const previewUrlRef = React.useRef<string | null>(null)

  const replacePreviewUrl = React.useCallback((nextUrl: string | null) => {
    if (previewUrlRef.current) {
      URL.revokeObjectURL(previewUrlRef.current)
    }
    previewUrlRef.current = nextUrl
    setPreviewUrl(nextUrl)
  }, [])

  // Cleanup ObjectURL and any active predict request on unmount
  React.useEffect(() => {
    return () => {
      predictAbortRef.current?.abort()
      if (previewUrlRef.current) {
        URL.revokeObjectURL(previewUrlRef.current)
      }
    }
  }, [])

  // Fetch latest saved history for authenticated user (never reads Guest cache)
  React.useEffect(() => {
    if (!isAuthenticated || !token) {
      return
    }
    const controller = new AbortController()
    const loadLatest = async () => {
      try {
        const latest = await getLatestHistory(token, controller.signal)
        if (!controller.signal.aborted) {
          setUserHistoryState({ token, item: latest, error: null })
        }
      } catch (error) {
        if (controller.signal.aborted) return
        if (error instanceof ApiError && error.status === 401) {
          clearSession()
          return
        }
        setUserHistoryState({
          token,
          item: null,
          error:
            error instanceof ApiError
              ? error.userMessage
              : 'Không thể tải phiên gần đây từ tài khoản.',
        })
      }
    }
    void loadLatest()
    return () => controller.abort()
  }, [isAuthenticated, token, clearSession])

  const analyzeFile = React.useCallback(
    async (file: File, source: ScanTab) => {
      predictAbortRef.current?.abort()
      const controller = new AbortController()
      predictAbortRef.current = controller

      const nextUrl = URL.createObjectURL(file)
      replacePreviewUrl(nextUrl)
      setSourceTab(source)
      setSelectedFile(file)
      setPrediction(null)
      setPredictError(null)
      setSaveError(null)
      setIsScanning(true)

      try {
        const result = await predictWasteImage(file, file.name, controller.signal)
        if (controller.signal.aborted) return
        setPrediction(result)
        setScanId((prev) => prev + 1)
      } catch (error) {
        if (controller.signal.aborted) return
        const apiError =
          error instanceof ApiError
            ? error
            : new ApiError({
                status: 500,
                detail: 'Unexpected prediction error',
                userMessage: 'Không thể phân loại ảnh lúc này. Vui lòng thử lại.',
              })
        setPrediction(null)
        setPredictError(apiError)
        toast.error(apiError.userMessage)
      } finally {
        if (!controller.signal.aborted) {
          setIsScanning(false)
        }
      }
    },
    [replacePreviewUrl],
  )

  const handleRetryScan = () => {
    if (!selectedFile || !sourceTab) return
    void analyzeFile(selectedFile, sourceTab)
  }

  const handleClearScan = () => {
    predictAbortRef.current?.abort()
    replacePreviewUrl(null)
    setSourceTab(null)
    setSelectedFile(null)
    setPrediction(null)
    setPredictError(null)
    setSaveError(null)
    setIsScanning(false)
    setCameraResetKey((prev) => prev + 1)
  }

  const handleSaveSession = async (data: SaveSessionFormData): Promise<boolean> => {
    setSaveError(null)
    setIsSaving(true)

    try {
      if (!isAuthenticated || !token) {
        const record: GuestSessionRecord = {
          id: generateGuestId(),
          label: data.label,
          confidence: data.confidence,
          quantity: data.quantity,
          unit: data.unit,
          estimated_value: data.estimatedValue,
          recyclable: WASTE_CATALOG[data.label].recyclable,
          filename: data.filename,
          note: data.note,
          created_at: new Date().toISOString(),
        }
        const stored = saveGuestSession(record)
        setGuestSession(record)
        if (stored) {
          toast.success('Đã lưu phiên gần nhất trên trình duyệt (Chế độ Khách).')
        } else {
          toast.warning(
            'Đã hiển thị phiên gần nhất, nhưng trình duyệt không cho phép ghi vào bộ nhớ cục bộ.',
          )
        }
        return true
      }

      const created = await createHistory(token, {
        label: data.label,
        confidence: data.confidence,
        quantity: data.quantity,
        unit: data.unit,
        estimated_value: data.estimatedValue,
        filename: data.filename,
        note: data.note,
      })
      setUserHistoryState({ token, item: created, error: null })
      toast.success('Đã lưu phiên phân loại vào lịch sử tài khoản.')
      return true
    } catch (error) {
      if (error instanceof ApiError && error.status === 401) {
        clearSession()
        toast.error('Phiên đăng nhập đã hết hạn. Vui lòng đăng nhập lại.')
        navigate('/account')
        return false
      }
      const message =
        error instanceof ApiError
          ? error.userMessage
          : 'Không thể lưu phiên phân loại. Vui lòng thử lại.'
      setSaveError(message)
      toast.error(message)
      return false
    } finally {
      setIsSaving(false)
    }
  }

  const matchedUserHistory =
    isAuthenticated && token && userHistoryState?.token === token ? userHistoryState : null
  const isRecentLoading =
    isAuthLoading || Boolean(isAuthenticated && token && matchedUserHistory === null)
  const displayedRecentSession = isAuthenticated
    ? (matchedUserHistory?.item ?? null)
    : guestSession
  const displayedHistoryError = isAuthenticated ? (matchedUserHistory?.error ?? null) : null
  const activeTabPredictError = sourceTab === activeTab ? predictError : null
  const activeTabPrediction = sourceTab === activeTab ? prediction : null

  return (
    <div className="space-y-6">
      <section className="space-y-1.5">
        <h1 className="text-2xl font-bold tracking-tight text-foreground sm:text-3xl">
          Phân loại rác bằng AI
        </h1>
        <p className="max-w-2xl text-sm text-muted-foreground sm:text-base">
          Tải ảnh hoặc chụp trực tiếp để nhận diện 6 nhóm rác và ước tính giá trị ve chai theo số lượng hoặc khối lượng thực tế.
        </p>
      </section>

      <div className="grid grid-cols-1 gap-6 lg:grid-cols-12">
        {/* Cột trái (Desktop): Banner trạng thái + Phiên gần nhất */}
        <div className="order-2 space-y-6 lg:order-1 lg:col-span-5">
          <div className="hidden lg:block">
            <StatusBanner />
          </div>
          <RecentSessionCard
            session={displayedRecentSession}
            isAuthenticated={isAuthenticated}
            isLoading={isRecentLoading}
            errorMessage={displayedHistoryError}
          />
        </div>

        {/* Cột phải (Desktop) / Trên cùng (Mobile): Banner gọn (Mobile) + Khung Quét AI (Scan-first) */}
        <section className="order-1 space-y-5 lg:order-2 lg:col-span-7" aria-label="Khu vực quét rác AI">
          <div className="lg:hidden">
            <StatusBanner />
          </div>

          <Card>
            <CardHeader>
              <div className="flex flex-wrap items-center justify-between gap-2">
                <CardTitle className="text-lg font-bold">Khung quét AI</CardTitle>
                <Badge className="bg-primary-light text-primary-dark">
                  ResNet-18 · 6 nhóm rác
                </Badge>
              </div>
              <CardDescription>
                Chọn tải ảnh từ thiết bị hoặc chụp trực tiếp bằng camera.
              </CardDescription>
            </CardHeader>

            <CardContent className="space-y-5">
              <Tabs
                value={activeTab}
                onValueChange={(value) => {
                  if (value === 'upload' || value === 'camera') {
                    setActiveTab(value)
                    if (value === 'camera') {
                      setCameraResetKey((prev) => prev + 1)
                    }
                  }
                }}
                className="w-full"
              >
                <TabsList className="grid h-13 w-full grid-cols-2 rounded-xl bg-muted p-1 sm:h-11">
                  <TabsTrigger value="upload" className="rounded-lg font-semibold">
                    <Upload className="size-4" aria-hidden="true" />
                    <span>Tải ảnh lên</span>
                  </TabsTrigger>
                  <TabsTrigger value="camera" className="rounded-lg font-semibold">
                    <Camera className="size-4" aria-hidden="true" />
                    <span>Chụp Live</span>
                  </TabsTrigger>
                </TabsList>

                <TabsContent value="upload" className="mt-4">
                  <UploadTab
                    previewUrl={sourceTab === 'upload' ? previewUrl : null}
                    selectedFile={sourceTab === 'upload' ? selectedFile : null}
                    isScanning={isScanning}
                    onSelectFile={(file) => void analyzeFile(file, 'upload')}
                    onClear={handleClearScan}
                  />
                </TabsContent>

                <TabsContent value="camera" className="mt-4">
                  <LiveCameraTab
                    isActive={activeTab === 'camera'}
                    isScanning={isScanning}
                    capturedPreviewUrl={sourceTab === 'camera' ? previewUrl : null}
                    sessionResetKey={cameraResetKey}
                    onCaptureFile={(file) => void analyzeFile(file, 'camera')}
                    onRetake={handleClearScan}
                    onSwitchToUpload={() => setActiveTab('upload')}
                  />
                </TabsContent>
              </Tabs>

              {/* Lỗi gọi POST /api/predict — không bao giờ dùng kết quả giả */}
              {activeTabPredictError && !isScanning && (
                <div
                  role="alert"
                  className="flex flex-col gap-3 rounded-2xl border border-destructive/35 bg-destructive/5 p-4 sm:flex-row sm:items-start sm:justify-between"
                >
                  <div className="flex items-start gap-3">
                    <AlertCircle
                      className="mt-0.5 size-5 shrink-0 text-destructive"
                      aria-hidden="true"
                    />
                    <div className="space-y-1">
                      <div className="flex flex-wrap items-center gap-2">
                        <p className="text-sm font-bold text-destructive">
                          Không thể phân loại ảnh
                        </p>
                        {activeTabPredictError.status > 0 && (
                          <Badge variant="destructive" className="font-mono text-[11px]">
                            HTTP {activeTabPredictError.status}
                          </Badge>
                        )}
                      </div>
                      <p className="text-xs leading-relaxed text-destructive/90">
                        {activeTabPredictError.userMessage}
                      </p>
                    </div>
                  </div>

                  {selectedFile && (
                    <Button
                      type="button"
                      size="sm"
                      variant="outline"
                      onClick={handleRetryScan}
                      className="shrink-0 border-destructive/30 text-destructive hover:bg-destructive/10"
                    >
                      <RefreshCw className="size-3.5" aria-hidden="true" />
                      <span>Thử lại</span>
                    </Button>
                  )}
                </div>
              )}

              {/* Kết quả AI & Form Nhập Số lượng/Khối lượng & Lưu */}
              {activeTabPrediction && !isScanning && (
                <ScanResultAndSaveCard
                  key={scanId}
                  prediction={activeTabPrediction}
                  isAuthenticated={isAuthenticated}
                  isSaving={isSaving}
                  saveError={saveError}
                  onSave={handleSaveSession}
                  onResetScan={handleClearScan}
                />
              )}

              {/* 6 nhóm hỗ trợ gọn (chỉ hiện khi chưa có kết quả để giữ mật độ < 50%) */}
              {!activeTabPrediction && (
                <div className="space-y-2 border-t border-border pt-4">
                  <p className="text-xs font-semibold tracking-wide text-muted-foreground uppercase">
                    6 nhóm phân loại hỗ trợ
                  </p>
                  <div className="flex flex-wrap gap-2">
                    {WASTE_LIST.map((item) => (
                      <Badge
                        key={item.key}
                        variant="outline"
                        className={cn(
                          'h-7 rounded-full px-3 text-xs font-semibold',
                          item.badgeClassName,
                        )}
                      >
                        {item.nameVi}
                      </Badge>
                    ))}
                  </div>
                </div>
              )}
            </CardContent>
          </Card>
        </section>
      </div>
    </div>
  )
}
