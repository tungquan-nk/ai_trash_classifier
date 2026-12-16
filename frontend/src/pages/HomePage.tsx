import * as React from 'react'
import { AlertCircle, ArrowRight, Camera, History, RefreshCw, Upload } from 'lucide-react'
import { Link, useNavigate } from 'react-router-dom'
import { toast } from 'sonner'
import { Badge } from '@/components/ui/badge'
import { Button, buttonVariants } from '@/components/ui/button'
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
} from '@/components/ui/card'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { GuestScanResultCard } from '@/features/scanner/GuestScanResultCard'
import { LiveCameraTab } from '@/features/scanner/LiveCameraTab'
import {
  ScanResultAndSaveCard,
  type SaveSessionFormData,
} from '@/features/scanner/ScanResultAndSaveCard'
import { UploadTab } from '@/features/scanner/UploadTab'
import {
  ApiError,
  createHistory,
  predictWasteImage,
  type PredictionResponse,
} from '@/lib/api'
import { useAuth } from '@/lib/auth-context'
import {
  clearGuestScan,
  readGuestScan,
  saveGuestScan,
  type GuestScanSnapshot,
  type ScanSourceTab,
} from '@/lib/guestCache'
import { cn } from '@/lib/utils'
import { WASTE_LIST } from '@/lib/wasteCatalog'

export function HomePage() {
  const navigate = useNavigate()
  const { token, isAuthenticated, clearSession } = useAuth()

  const [activeTab, setActiveTab] = React.useState<ScanSourceTab>('camera')
  const [sourceTab, setSourceTab] = React.useState<ScanSourceTab | null>(null)
  const [selectedFile, setSelectedFile] = React.useState<File | null>(null)
  const [previewUrl, setPreviewUrl] = React.useState<string | null>(null)

  const [isScanning, setIsScanning] = React.useState(false)
  const [prediction, setPrediction] = React.useState<PredictionResponse | null>(null)
  const [scanId, setScanId] = React.useState(0)
  const [cameraResetKey, setCameraResetKey] = React.useState(0)
  const [predictError, setPredictError] = React.useState<ApiError | null>(null)

  const [isSaving, setIsSaving] = React.useState(false)
  const [saveError, setSaveError] = React.useState<string | null>(null)

  const [guestSnapshot, setGuestSnapshot] = React.useState<GuestScanSnapshot | null>(() =>
    readGuestScan(),
  )

  const predictAbortRef = React.useRef<AbortController | null>(null)
  const previewUrlRef = React.useRef<string | null>(null)

  const replacePreviewUrl = React.useCallback((nextUrl: string | null) => {
    if (previewUrlRef.current) {
      URL.revokeObjectURL(previewUrlRef.current)
    }
    previewUrlRef.current = nextUrl
    setPreviewUrl(nextUrl)
  }, [])

  React.useEffect(() => {
    return () => {
      predictAbortRef.current?.abort()
      if (previewUrlRef.current) {
        URL.revokeObjectURL(previewUrlRef.current)
      }
    }
  }, [])

  const analyzeFile = React.useCallback(
    async (file: File, source: ScanSourceTab) => {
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
        if (!isAuthenticated) {
          const snapshot: GuestScanSnapshot = {
            sourceTab: source,
            prediction: result,
            selectedIndex: 0,
            scannedAt: new Date().toISOString(),
          }
          saveGuestScan(snapshot)
          setGuestSnapshot(snapshot)
        }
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
    [isAuthenticated, replacePreviewUrl],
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
    if (!isAuthenticated) {
      clearGuestScan()
      setGuestSnapshot(null)
    }
  }

  const handleSelectGuestCandidate = (index: number) => {
    if (!guestSnapshot) return
    const nextSnapshot: GuestScanSnapshot = {
      ...guestSnapshot,
      selectedIndex: index,
    }
    saveGuestScan(nextSnapshot)
    setGuestSnapshot(nextSnapshot)
  }

  const handleSaveSession = async (data: SaveSessionFormData): Promise<boolean> => {
    if (!isAuthenticated || !token) return false
    setSaveError(null)
    setIsSaving(true)

    try {
      await createHistory(token, {
        label: data.label,
        confidence: data.confidence,
        quantity: data.quantity,
        unit: data.unit,
        estimated_value: data.estimatedValue,
        filename: data.filename,
        note: data.note,
      })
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

  const activeTabPredictError = sourceTab === activeTab ? predictError : null
  const activeTabPrediction = sourceTab === activeTab ? prediction : null
  const showGuestResult =
    !isAuthenticated && !isScanning && !activeTabPredictError && guestSnapshot !== null
  const showAuthResult = isAuthenticated && !isScanning && activeTabPrediction !== null
  const hasVisibleResult = showGuestResult || showAuthResult

  return (
    <div className="mx-auto max-w-3xl space-y-4">
      <section aria-label="Khu vực quét rác AI">
        <Card>
          <CardHeader>
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h1 className="text-xl font-bold tracking-tight text-foreground sm:text-2xl">
                Khung quét AI
              </h1>
              <Badge className="bg-primary-light text-primary-dark">
                ResNet-50 · 10 nhóm rác
              </Badge>
            </div>
            <CardDescription>
              Chụp trực tiếp bằng camera hoặc tải ảnh từ thiết bị để nhận diện 10 nhóm rác ngay lập tức.
            </CardDescription>
          </CardHeader>

          <CardContent className="space-y-5">
            <Tabs
              value={activeTab}
              onValueChange={(value) => {
                if (value === 'camera' || value === 'upload') {
                  setActiveTab(value)
                  if (value === 'camera') {
                    setCameraResetKey((prev) => prev + 1)
                  }
                }
              }}
              className="w-full"
            >
              <TabsList className="grid h-13 w-full grid-cols-2 rounded-xl bg-muted p-1 sm:h-11">
                <TabsTrigger value="camera" className="rounded-lg font-semibold">
                  <Camera className="size-4" aria-hidden="true" />
                  <span>Chụp Live</span>
                </TabsTrigger>
                <TabsTrigger value="upload" className="rounded-lg font-semibold">
                  <Upload className="size-4" aria-hidden="true" />
                  <span>Tải ảnh lên</span>
                </TabsTrigger>
              </TabsList>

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

              <TabsContent value="upload" className="mt-4">
                <UploadTab
                  previewUrl={sourceTab === 'upload' ? previewUrl : null}
                  selectedFile={sourceTab === 'upload' ? selectedFile : null}
                  isScanning={isScanning}
                  onSelectFile={(file) => void analyzeFile(file, 'upload')}
                  onClear={handleClearScan}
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
                    className="h-11 shrink-0 border-destructive/30 text-destructive hover:bg-destructive/10 sm:h-9"
                  >
                    <RefreshCw className="size-3.5" aria-hidden="true" />
                    <span>Thử lại</span>
                  </Button>
                )}
              </div>
            )}

            {/* Kết quả dành cho Khách (sessionStorage + gợi ý tiết kiệm ví dụ cố định, không form) */}
            {showGuestResult && guestSnapshot && (
              <GuestScanResultCard
                prediction={guestSnapshot.prediction}
                selectedIndex={guestSnapshot.selectedIndex}
                onSelectIndex={handleSelectGuestCandidate}
                onResetScan={handleClearScan}
              />
            )}

            {/* Kết quả & Form nhập số lượng/kg dành cho User đã đăng nhập */}
            {showAuthResult && activeTabPrediction && (
              <ScanResultAndSaveCard
                key={scanId}
                prediction={activeTabPrediction}
                isSaving={isSaving}
                saveError={saveError}
                onSave={handleSaveSession}
                onResetScan={handleClearScan}
              />
            )}

            {/* 10 nhóm hỗ trợ gọn (ẩn khi đã có kết quả để giữ mật độ < 50%) */}
            {!hasVisibleResult && (
              <div className="space-y-2 border-t border-border pt-4">
                <p className="text-xs font-semibold tracking-wide text-muted-foreground uppercase">
                  10 nhóm phân loại hỗ trợ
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

      {isAuthenticated && (
        <div className="flex justify-end">
          <Link
            to="/management"
            className={cn(
              buttonVariants({ variant: 'outline', size: 'default' }),
              'w-full bg-card sm:w-auto',
            )}
          >
            <History className="size-4" aria-hidden="true" />
            <span>Xem phiên lưu gần đây</span>
            <ArrowRight className="size-4" aria-hidden="true" />
          </Link>
        </div>
      )}
    </div>
  )
}
