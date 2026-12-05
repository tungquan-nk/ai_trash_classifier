import type * as React from 'react'
import { AlertCircle } from 'lucide-react'
import { Badge } from '@/components/ui/badge'

interface AuthErrorAlertProps {
  title: string
  status: number
  message: string
  action?: React.ReactNode
}

export function AuthErrorAlert({
  title,
  status,
  message,
  action,
}: AuthErrorAlertProps) {
  return (
    <div
      role="alert"
      className="space-y-2 rounded-xl border border-destructive/35 bg-destructive/5 p-3.5 text-destructive"
    >
      <div className="flex items-start gap-2.5">
        <AlertCircle className="mt-0.5 size-4 shrink-0" aria-hidden="true" />
        <div className="space-y-1">
          <div className="flex flex-wrap items-center gap-2">
            <p className="text-xs font-bold">{title}</p>
            {status > 0 && (
              <Badge variant="destructive" className="font-mono text-[10px]">
                HTTP {status}
              </Badge>
            )}
          </div>
          <p className="text-xs leading-relaxed text-destructive/90">{message}</p>
        </div>
      </div>
      {action}
    </div>
  )
}
