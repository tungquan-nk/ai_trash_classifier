import * as React from 'react'
import { FileWarning, ImageUp, Loader2, Upload, X } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { cn } from '@/lib/utils'

interface UploadTabProps {
  previewUrl: string | null
  selectedFile: File | null
  isScanning: boolean
  onSelectFile: (file: File) => void
  onClear: () => void
}

function formatFileSize(bytes: number): string {
  if (bytes < 1024) return `${bytes} B`
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`
  return `${(bytes / (1024 * 1024)).toFixed(2)} MB`
}

export function UploadTab({
  previewUrl,
  selectedFile,
  isScanning,
  onSelectFile,
  onClear,
}: UploadTabProps) {
  const inputRef = React.useRef<HTMLInputElement>(null)
  const [isDragging, setIsDragging] = React.useState(false)
  const [failedPreviewUrl, setFailedPreviewUrl] = React.useState<string | null>(null)
  const isImageBroken = Boolean(previewUrl && failedPreviewUrl === previewUrl)

  const openFilePicker = () => {
    if (isScanning) return
    inputRef.current?.click()
  }

  const handleFileChange = (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0]
    if (file) {
      onSelectFile(file)
    }
    // Reset value so re-selecting the exact same file still fires onChange
    event.target.value = ''
  }

  const handleDragOver = (event: React.DragEvent<HTMLDivElement>) => {
    event.preventDefault()
    if (!isScanning && !isDragging) {
      setIsDragging(true)
    }
  }

  const handleDragLeave = (event: React.DragEvent<HTMLDivElement>) => {
    event.preventDefault()
    if (event.currentTarget.contains(event.relatedTarget as Node | null)) return
    setIsDragging(false)
  }

  const handleDrop = (event: React.DragEvent<HTMLDivElement>) => {
    event.preventDefault()
    setIsDragging(false)
    if (isScanning) return
    const file = event.dataTransfer.files?.[0]
    if (file) {
      onSelectFile(file)
    }
  }

  const handleDropzoneKeyDown = (event: React.KeyboardEvent<HTMLDivElement>) => {
    if (event.key === 'Enter' || event.key === ' ') {
      event.preventDefault()
      openFilePicker()
    }
  }

  return (
    <div className="space-y-3">
      <input
        ref={inputRef}
        type="file"
        accept="image/*"
        onChange={handleFileChange}
        className="sr-only"
        aria-label="Chọn tệp ảnh rác để phân loại"
        disabled={isScanning}
      />

      {!previewUrl ? (
        <div
          role="button"
          tabIndex={isScanning ? -1 : 0}
          aria-disabled={isScanning}
          aria-label="Kéo thả ảnh vào đây hoặc nhấn để chọn ảnh từ thiết bị"
          onClick={openFilePicker}
          onKeyDown={handleDropzoneKeyDown}
          onDragOver={handleDragOver}
          onDragLeave={handleDragLeave}
          onDrop={handleDrop}
          className={cn(
            'flex min-h-56 cursor-pointer flex-col items-center justify-center rounded-2xl border-2 border-dashed px-6 py-9 text-center transition-colors focus-visible:outline-none focus-visible:ring-3 focus-visible:ring-ring/50',
            isDragging
              ? 'border-primary bg-primary-light/70'
              : 'border-primary/35 bg-primary-light/30 hover:border-primary hover:bg-primary-light/50',
            isScanning && 'pointer-events-none opacity-60',
          )}
        >
          <span
            className="mb-3 flex size-14 items-center justify-center rounded-2xl bg-primary-light text-primary-dark"
            aria-hidden="true"
          >
            <ImageUp className="size-7" />
          </span>
          <p className="text-base font-bold text-foreground">
            {isDragging ? 'Thả ảnh vào đây để quét ngay' : 'Kéo thả ảnh hoặc nhấn để chọn'}
          </p>
          <p className="mt-1.5 max-w-sm text-xs text-muted-foreground sm:text-sm">
            Hỗ trợ JPG, PNG, WebP (tối đa 10 MB). Ảnh sẽ được gửi trực tiếp tới mô hình AI ResNet-18.
          </p>
          <span className="mt-4 inline-flex h-11 items-center gap-2 rounded-xl bg-primary px-5 text-sm font-semibold text-primary-foreground shadow-xs">
            <Upload className="size-4" aria-hidden="true" />
            <span>Chọn ảnh từ thiết bị</span>
          </span>
        </div>
      ) : (
        <div
          onDragOver={handleDragOver}
          onDragLeave={handleDragLeave}
          onDrop={handleDrop}
          className={cn(
            'overflow-hidden rounded-2xl border bg-muted/20 transition-colors',
            isDragging ? 'border-primary ring-2 ring-primary/30' : 'border-border',
          )}
        >
          <div className="relative flex max-h-72 min-h-52 items-center justify-center bg-slate-950/5">
            {isImageBroken ? (
              <div className="flex flex-col items-center justify-center px-6 py-10 text-center">
                <span
                  className="mb-3 flex size-12 items-center justify-center rounded-2xl bg-destructive/10 text-destructive"
                  aria-hidden="true"
                >
                  <FileWarning className="size-6" />
                </span>
                <p className="text-sm font-bold text-foreground">
                  Không thể hiển thị bản xem trước
                </p>
                <p className="mt-1 max-w-xs text-xs text-muted-foreground">
                  Tệp đã chọn không phải là định dạng ảnh hợp lệ hoặc tệp ảnh đã bị hỏng.
                </p>
              </div>
            ) : (
              <img
                src={previewUrl}
                alt={selectedFile ? `Ảnh đã chọn: ${selectedFile.name}` : 'Ảnh rác đang phân loại'}
                onError={() => setFailedPreviewUrl(previewUrl)}
                className="max-h-72 w-full object-contain"
              />
            )}
            {isScanning && (
              <div
                role="status"
                aria-live="polite"
                className="absolute inset-0 flex flex-col items-center justify-center gap-2.5 bg-slate-950/55 text-white backdrop-blur-[2px]"
              >
                <Loader2 className="size-8 animate-spin text-primary" aria-hidden="true" />
                <p className="text-sm font-semibold">Đang phân tích bằng AI ResNet-18...</p>
              </div>
            )}
          </div>

          <div className="flex flex-wrap items-center justify-between gap-3 border-t border-border bg-card px-4 py-3">
            <div className="min-w-0 flex-1">
              <p className="truncate text-sm font-semibold text-foreground" title={selectedFile?.name}>
                {selectedFile?.name ?? 'Ảnh đã tải lên'}
              </p>
              {selectedFile && (
                <p className="text-xs text-muted-foreground">
                  {formatFileSize(selectedFile.size)}
                </p>
              )}
            </div>

            <div className="flex flex-wrap items-center gap-2">
              <Button
                type="button"
                size="sm"
                variant="outline"
                onClick={openFilePicker}
                disabled={isScanning}
                className="h-11 sm:h-9"
              >
                <Upload className="size-3.5" aria-hidden="true" />
                <span>Đổi ảnh</span>
              </Button>
              <Button
                type="button"
                size="icon-sm"
                variant="ghost"
                onClick={onClear}
                disabled={isScanning}
                aria-label="Xóa ảnh đã chọn"
                className="size-11 sm:size-9"
              >
                <X className="size-4" aria-hidden="true" />
              </Button>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
