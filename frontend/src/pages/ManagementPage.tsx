import * as React from 'react'
import { AlertCircle, RefreshCw } from 'lucide-react'
import { useNavigate } from 'react-router-dom'
import { toast } from 'sonner'
import { Badge } from '@/components/ui/badge'
import { Button } from '@/components/ui/button'
import { Card, CardContent } from '@/components/ui/card'
import { getLocalTzOffsetMinutes } from '@/features/management/formatters'
import { GuestGateCard } from '@/features/management/GuestGateCard'
import { HistoryDetailDialog } from '@/features/management/HistoryDetailDialog'
import { HistoryListSection } from '@/features/management/HistoryListSection'
import { KpiSummaryGrid } from '@/features/management/KpiSummaryGrid'
import { ManagementFilterBar } from '@/features/management/ManagementFilterBar'
import { SavingsOverviewChart } from '@/features/management/SavingsOverviewChart'
import { ScrapBasketCard } from '@/features/management/ScrapBasketCard'
import {
  ApiError,
  deleteHistoryItem,
  getHistoryList,
  getHistorySummary,
  type HistoryItem,
  type HistoryListResponse,
  type HistoryPeriod,
  type HistorySummaryResponse,
} from '@/lib/api'
import { useAuth } from '@/lib/auth-context'
import type { WasteLabel } from '@/lib/wasteCatalog'

const PAGE_SIZE = 10

interface ManagementDataState {
  signature: string
  list: HistoryListResponse | null
  summary: HistorySummaryResponse | null
  error: string | null
}

export function ManagementPage() {
  const navigate = useNavigate()
  const { token, isAuthenticated, isLoading: isAuthLoading, clearSession } = useAuth()

  const [period, setPeriod] = React.useState<HistoryPeriod>('all')
  const [wasteType, setWasteType] = React.useState<WasteLabel | null>(null)
  const [searchInput, setSearchInput] = React.useState('')
  const [debouncedSearch, setDebouncedSearch] = React.useState('')
  const [page, setPage] = React.useState(1)
  const [refreshTick, setRefreshTick] = React.useState(0)

  const [dataState, setDataState] = React.useState<ManagementDataState | null>(null)
  const [selectedItem, setSelectedItem] = React.useState<HistoryItem | null>(null)
  const [isDeleting, setIsDeleting] = React.useState(false)
  const [deleteError, setDeleteError] = React.useState<string | null>(null)

  React.useEffect(() => {
    const timer = window.setTimeout(() => {
      setDebouncedSearch(searchInput)
      setPage(1)
    }, 300)
    return () => window.clearTimeout(timer)
  }, [searchInput])

  const requestSignature =
    isAuthenticated && token
      ? `${token}:${period}:${wasteType ?? 'all'}:${debouncedSearch.trim()}:${page}:${refreshTick}`
      : null

  React.useEffect(() => {
    if (!isAuthenticated || !token || !requestSignature) {
      return
    }
    const controller = new AbortController()
    const tzOffsetMinutes = getLocalTzOffsetMinutes()

    const fetchManagementData = async () => {
      try {
        const [list, summary] = await Promise.all([
          getHistoryList(
            token,
            {
              period,
              waste_type: wasteType,
              search: debouncedSearch,
              page,
              page_size: PAGE_SIZE,
            },
            controller.signal,
          ),
          getHistorySummary(
            token,
            {
              period,
              waste_type: wasteType,
              search: debouncedSearch,
              tz_offset_minutes: tzOffsetMinutes,
            },
            controller.signal,
          ),
        ])
        if (controller.signal.aborted) return
        setDataState({
          signature: requestSignature,
          list,
          summary,
          error: null,
        })
      } catch (error) {
        if (controller.signal.aborted) return
        if (error instanceof ApiError && error.status === 401) {
          clearSession()
          toast.error('Phiên đăng nhập đã hết hạn. Vui lòng đăng nhập lại.')
          navigate('/account')
          return
        }
        const message =
          error instanceof ApiError
            ? error.userMessage
            : 'Không thể tải dữ liệu quản lý lúc này. Vui lòng thử lại.'
        setDataState((prev) => ({
          signature: requestSignature,
          list: prev?.signature.startsWith(`${token}:`) ? prev.list : null,
          summary: prev?.signature.startsWith(`${token}:`) ? prev.summary : null,
          error: message,
        }))
      }
    }

    void fetchManagementData()
    return () => controller.abort()
  }, [
    isAuthenticated,
    token,
    requestSignature,
    period,
    wasteType,
    debouncedSearch,
    page,
    clearSession,
    navigate,
  ])

  const handleResetFilters = () => {
    setPeriod('all')
    setWasteType(null)
    setSearchInput('')
    setDebouncedSearch('')
    setPage(1)
  }

  const handleDeleteSession = async (historyId: number) => {
    if (!token || isDeleting) return
    setIsDeleting(true)
    setDeleteError(null)
    try {
      await deleteHistoryItem(token, historyId)
      setSelectedItem(null)
      toast.success('Đã xóa phiên phân loại và cập nhật lại giỏ ve chai.')
      const currentItemsCount = activeData?.list?.items.length ?? 0
      if (currentItemsCount <= 1 && page > 1) {
        setPage((prev) => Math.max(1, prev - 1))
      }
      setRefreshTick((prev) => prev + 1)
    } catch (error) {
      if (error instanceof ApiError && error.status === 401) {
        setSelectedItem(null)
        clearSession()
        toast.error('Phiên đăng nhập đã hết hạn. Vui lòng đăng nhập lại.')
        navigate('/account')
        return
      }
      const message =
        error instanceof ApiError
          ? error.userMessage
          : 'Không thể xóa phiên phân loại. Vui lòng thử lại.'
      setDeleteError(message)
      toast.error(message)
    } finally {
      setIsDeleting(false)
    }
  }

  const activeData =
    isAuthenticated && token && dataState?.signature.startsWith(`${token}:`)
      ? dataState
      : null
  const isInitialLoading = Boolean(isAuthenticated && token && activeData === null)
  const isFetching = Boolean(
    isAuthenticated && requestSignature && dataState?.signature !== requestSignature,
  )
  const hasActiveFilters =
    period !== 'all' || wasteType !== null || searchInput.trim().length > 0

  return (
    <div className="space-y-6">
      <div className="flex flex-col gap-2 sm:flex-row sm:items-end sm:justify-between">
        <section className="space-y-1.5">
          <h1 className="text-2xl font-bold tracking-tight text-foreground sm:text-3xl">
            Quản lý & Giỏ ve chai
          </h1>
          <p className="text-sm text-muted-foreground sm:text-base">
            Theo dõi tiền tiết kiệm, giỏ ve chai hiện tại và lịch sử phân loại theo thời gian.
          </p>
        </section>

        {isAuthenticated && isFetching && (
          <Badge variant="outline" className="self-start border-primary/35 bg-primary-light/60 text-primary-dark">
            Đang đồng bộ...
          </Badge>
        )}
      </div>

      {isAuthLoading ? (
        <div
          role="status"
          aria-busy="true"
          aria-label="Đang kiểm tra trạng thái đăng nhập"
          className="space-y-4"
        >
          <Card>
            <CardContent className="space-y-3 py-6">
              <div className="h-5 w-52 animate-pulse rounded-md bg-muted" />
              <div className="h-4 w-full animate-pulse rounded-md bg-muted" />
              <div className="h-11 w-44 animate-pulse rounded-xl bg-muted" />
            </CardContent>
          </Card>
        </div>
      ) : !isAuthenticated || !token ? (
        <GuestGateCard />
      ) : (
        <>
          <ManagementFilterBar
            period={period}
            wasteType={wasteType}
            search={searchInput}
            hasActiveFilters={hasActiveFilters}
            onPeriodChange={(next) => {
              setPeriod(next)
              setPage(1)
            }}
            onWasteTypeChange={(next) => {
              setWasteType(next)
              setPage(1)
            }}
            onSearchChange={setSearchInput}
            onResetFilters={handleResetFilters}
          />

          {activeData?.error && (
            <div
              role="alert"
              className="flex flex-col gap-3 rounded-2xl border border-destructive/35 bg-destructive/5 p-4 sm:flex-row sm:items-center sm:justify-between"
            >
              <div className="flex items-start gap-2.5 text-destructive">
                <AlertCircle className="mt-0.5 size-4 shrink-0" aria-hidden="true" />
                <p className="text-xs font-medium sm:text-sm">{activeData.error}</p>
              </div>
              <Button
                type="button"
                size="sm"
                variant="outline"
                onClick={() => setRefreshTick((prev) => prev + 1)}
                className="shrink-0 border-destructive/30 text-destructive hover:bg-destructive/10"
              >
                <RefreshCw className="size-3.5" aria-hidden="true" />
                <span>Thử lại</span>
              </Button>
            </div>
          )}

          <KpiSummaryGrid
            summary={activeData?.summary ?? null}
            isLoading={isInitialLoading || isFetching}
          />

          <div className="grid grid-cols-1 gap-6 lg:grid-cols-12">
            <div className="lg:col-span-7">
              <SavingsOverviewChart
                dailySeries={activeData?.summary?.daily_series ?? []}
                scrapBasket={activeData?.summary?.scrap_basket ?? []}
                totalEstimatedValue={activeData?.summary?.total_estimated_value ?? 0}
                isLoading={isInitialLoading || isFetching}
                hasActiveFilters={hasActiveFilters}
              />
            </div>

            <div className="lg:col-span-5">
              <ScrapBasketCard
                items={activeData?.summary?.scrap_basket ?? []}
                isLoading={isInitialLoading || isFetching}
                hasActiveFilters={hasActiveFilters}
              />
            </div>
          </div>

          <HistoryListSection
            items={activeData?.list?.items ?? []}
            total={activeData?.list?.total ?? 0}
            page={activeData?.list?.page ?? page}
            totalPages={activeData?.list?.total_pages ?? 0}
            isLoading={isInitialLoading || isFetching}
            hasActiveFilters={hasActiveFilters}
            onSelectItem={(item) => {
              setDeleteError(null)
              setSelectedItem(item)
            }}
            onPageChange={setPage}
            onResetFilters={handleResetFilters}
          />

          <HistoryDetailDialog
            item={selectedItem}
            open={selectedItem !== null}
            isDeleting={isDeleting}
            deleteError={deleteError}
            onOpenChange={(open) => {
              if (!open) {
                setSelectedItem(null)
                setDeleteError(null)
              }
            }}
            onDelete={handleDeleteSession}
          />
        </>
      )}
    </div>
  )
}
