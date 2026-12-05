import * as React from 'react'
import { Camera, CameraOff, Loader2, RefreshCw, SwitchCamera, Upload } from 'lucide-react'
import { Button } from '@/components/ui/button'

interface LiveCameraTabProps {
  isActive: boolean
  isScanning: boolean
  capturedPreviewUrl: string | null
  sessionResetKey?: number
  onCaptureFile: (file: File) => void
  onRetake: () => void
  onSwitchToUpload: () => void
}

function getCameraErrorMessage(error: unknown): string {
  if (typeof navigator === 'undefined' || !navigator.mediaDevices?.getUserMedia) {
    return 'Trình duyệt hoặc kết nối hiện tại không hỗ trợ truy cập camera (cần HTTPS hoặc localhost).'
  }
  if (error instanceof DOMException) {
    if (error.name === 'NotAllowedError' || error.name === 'PermissionDeniedError') {
      return 'Bạn đã từ chối quyền truy cập camera. Hãy cấp quyền trong trình duyệt hoặc chuyển sang tab Tải ảnh lên.'
    }
    if (error.name === 'NotFoundError' || error.name === 'DevicesNotFoundError') {
      return 'Không tìm thấy thiết bị camera trên máy này. Bạn có thể chuyển sang tab Tải ảnh lên.'
    }
    if (error.name === 'NotReadableError' || error.name === 'TrackStartError') {
      return 'Camera đang được ứng dụng khác sử dụng. Vui lòng đóng ứng dụng kia và thử lại.'
    }
  }
  return 'Không thể khởi động camera. Vui lòng thử lại hoặc dùng tab Tải ảnh lên.'
}

function buildCaptureFilename(): string {
  const now = new Date()
  const pad = (n: number) => String(n).padStart(2, '0')
  const stamp = `${now.getFullYear()}${pad(now.getMonth() + 1)}${pad(now.getDate())}-${pad(now.getHours())}${pad(now.getMinutes())}${pad(now.getSeconds())}`
  return `live-capture-${stamp}.jpg`
}

export function LiveCameraTab({
  isActive,
  isScanning,
  capturedPreviewUrl,
  sessionResetKey = 0,
  onCaptureFile,
  onRetake,
  onSwitchToUpload,
}: LiveCameraTabProps) {
  const videoRef = React.useRef<HTMLVideoElement | null>(null)
  const streamRef = React.useRef<MediaStream | null>(null)
  const requestIdRef = React.useRef(0)
  const [facingMode, setFacingMode] = React.useState<'environment' | 'user'>('environment')
  const [retryToken, setRetryToken] = React.useState(0)
  const [isCapturing, setIsCapturing] = React.useState(false)

  const sessionKey = `${isActive ? 'on' : 'off'}:${capturedPreviewUrl ? 'captured' : 'live'}:${facingMode}:${retryToken}:${sessionResetKey}`
  const [readySessionKey, setReadySessionKey] = React.useState<string | null>(null)
  const [errorState, setErrorState] = React.useState<{ key: string; message: string } | null>(null)

  const activeCameraError = errorState?.key === sessionKey ? errorState.message : null
  const status = activeCameraError
    ? 'error'
    : readySessionKey === sessionKey
      ? 'ready'
      : 'starting'

  const setVideoNode = React.useCallback((node: HTMLVideoElement | null) => {
    videoRef.current = node
    if (node && streamRef.current && node.srcObject !== streamRef.current) {
      node.srcObject = streamRef.current
      void node.play().catch(() => undefined)
    }
  }, [])

  const stopStream = React.useCallback(() => {
    if (streamRef.current) {
      for (const track of streamRef.current.getTracks()) {
        track.stop()
      }
      streamRef.current = null
    }
    if (videoRef.current) {
      videoRef.current.srcObject = null
    }
  }, [])

  // Start camera when tab is active and no frozen capture preview is shown; always clean up on leave/unmount
  React.useEffect(() => {
    if (!isActive || capturedPreviewUrl) {
      requestIdRef.current += 1
      stopStream()
      return
    }

    const requestId = ++requestIdRef.current
    stopStream()

    const connectCamera = async () => {
      if (typeof navigator === 'undefined' || !navigator.mediaDevices?.getUserMedia) {
        if (requestId === requestIdRef.current) {
          setErrorState({ key: sessionKey, message: getCameraErrorMessage(null) })
        }
        return
      }

      try {
        const stream = await navigator.mediaDevices.getUserMedia({
          video: {
            facingMode: { ideal: facingMode },
            width: { ideal: 1280 },
            height: { ideal: 720 },
          },
          audio: false,
        })
        if (requestId !== requestIdRef.current) {
          for (const track of stream.getTracks()) {
            track.stop()
          }
          return
        }
        streamRef.current = stream
        if (videoRef.current) {
          videoRef.current.srcObject = stream
          await videoRef.current.play().catch(() => undefined)
        }
        if (requestId === requestIdRef.current) {
          setErrorState(null)
          setReadySessionKey(sessionKey)
        }
      } catch (error) {
        if (requestId !== requestIdRef.current) return
        stopStream()
        setErrorState({ key: sessionKey, message: getCameraErrorMessage(error) })
      }
    }

    void connectCamera()
    return () => {
      requestIdRef.current += 1
      stopStream()
    }
  }, [isActive, capturedPreviewUrl, facingMode, retryToken, sessionKey, stopStream])

  const handleRetryCamera = () => {
    setRetryToken((prev) => prev + 1)
  }

  const handleCaptureFrame = () => {
    const video = videoRef.current
    if (!video || video.videoWidth === 0 || video.videoHeight === 0 || isCapturing || isScanning) {
      return
    }
    setIsCapturing(true)
    const canvas = document.createElement('canvas')
    canvas.width = video.videoWidth
    canvas.height = video.videoHeight
    const ctx = canvas.getContext('2d')
    if (!ctx) {
      setIsCapturing(false)
      setErrorState({
        key: sessionKey,
        message: 'Trình duyệt không hỗ trợ xử lý khung hình từ camera.',
      })
      return
    }
    ctx.drawImage(video, 0, 0, canvas.width, canvas.height)
    canvas.toBlob(
      (blob) => {
        setIsCapturing(false)
        if (!blob) {
          setErrorState({
            key: sessionKey,
            message: 'Không thể chụp ảnh từ camera. Vui lòng thử lại.',
          })
          return
        }
        const file = new File([blob], buildCaptureFilename(), { type: 'image/jpeg' })
        stopStream()
        setReadySessionKey(null)
        onCaptureFile(file)
      },
      'image/jpeg',
      0.92,
    )
  }

  const handleFlipCamera = () => {
    setFacingMode((prev) => (prev === 'environment' ? 'user' : 'environment'))
  }

  if (capturedPreviewUrl) {
    return (
      <div className="overflow-hidden rounded-2xl border border-border bg-muted/20">
        <div className="relative flex max-h-72 min-h-52 items-center justify-center bg-slate-950/5">
          <img
            src={capturedPreviewUrl}
            alt="Khung hình vừa chụp từ camera"
            className="max-h-72 w-full object-contain"
          />
          {isScanning && (
            <div
              role="status"
              aria-live="polite"
              className="absolute inset-0 flex flex-col items-center justify-center gap-2.5 bg-slate-950/55 text-white backdrop-blur-[2px]"
            >
              <Loader2 className="size-8 animate-spin text-primary" aria-hidden="true" />
              <p className="text-sm font-semibold">Đang phân tích ảnh vừa chụp...</p>
            </div>
          )}
        </div>
        <div className="flex flex-wrap items-center justify-between gap-2 border-t border-border bg-card px-4 py-3">
          <p className="text-xs font-medium text-muted-foreground">Ảnh chụp trực tiếp từ camera</p>
          <div className="flex items-center gap-2">
            <Button
              type="button"
              size="sm"
              variant="outline"
              onClick={onRetake}
              disabled={isScanning}
              className="h-11 sm:h-9"
            >
              <Camera className="size-3.5" aria-hidden="true" />
              <span>Chụp ảnh khác</span>
            </Button>
          </div>
        </div>
      </div>
    )
  }

  if (status === 'error') {
    return (
      <div
        role="alert"
        className="flex min-h-56 flex-col items-center justify-center rounded-2xl border border-dashed border-border bg-muted/40 px-6 py-8 text-center"
      >
        <span
          className="mb-3 flex size-14 items-center justify-center rounded-2xl bg-card text-muted-foreground shadow-xs"
          aria-hidden="true"
        >
          <CameraOff className="size-7" />
        </span>
        <p className="text-base font-bold text-foreground">Không thể mở camera</p>
        <p className="mt-1.5 max-w-md text-xs text-muted-foreground sm:text-sm">
          {activeCameraError}
        </p>
        <div className="mt-4 flex flex-wrap justify-center gap-2">
          <Button type="button" variant="outline" onClick={handleRetryCamera}>
            <RefreshCw className="size-4" aria-hidden="true" />
            <span>Thử bật lại camera</span>
          </Button>
          <Button type="button" variant="default" onClick={onSwitchToUpload}>
            <Upload className="size-4" aria-hidden="true" />
            <span>Chuyển sang Tải ảnh lên</span>
          </Button>
        </div>
      </div>
    )
  }

  return (
    <div className="space-y-3">
      <div className="relative overflow-hidden rounded-2xl border border-border bg-slate-950">
        <video
          ref={setVideoNode}
          autoPlay
          playsInline
          muted
          className="aspect-video w-full object-cover"
          aria-label="Khung xem trước camera trực tiếp"
        />

        {status !== 'ready' && (
          <div
            role="status"
            aria-live="polite"
            className="absolute inset-0 flex flex-col items-center justify-center gap-2 bg-slate-950/75 text-white"
          >
            <Loader2 className="size-7 animate-spin text-primary" aria-hidden="true" />
            <p className="text-xs font-semibold">Đang khởi động camera...</p>
          </div>
        )}

        {/* Subtle scanning corner guide */}
        {status === 'ready' && (
          <div
            aria-hidden="true"
            className="pointer-events-none absolute inset-6 rounded-xl border-2 border-primary/60"
          />
        )}
      </div>

      <div className="flex flex-wrap items-center justify-between gap-2">
        <Button
          type="button"
          variant="outline"
          onClick={handleFlipCamera}
          disabled={status !== 'ready' || isCapturing || isScanning}
        >
          <SwitchCamera className="size-4" aria-hidden="true" />
          <span>Đổi camera</span>
        </Button>

        <Button
          type="button"
          variant="default"
          className="flex-1 sm:flex-none"
          onClick={handleCaptureFrame}
          disabled={status !== 'ready' || isCapturing || isScanning}
        >
          {isCapturing ? (
            <Loader2 className="size-4 animate-spin" aria-hidden="true" />
          ) : (
            <Camera className="size-4" aria-hidden="true" />
          )}
          <span>{isCapturing ? 'Đang chụp...' : 'Chụp & Phân loại'}</span>
        </Button>
      </div>
    </div>
  )
}
