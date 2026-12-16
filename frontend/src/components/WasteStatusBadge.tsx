import { AlertTriangle, Leaf, Recycle, Trash2 } from 'lucide-react'
import { Badge } from '@/components/ui/badge'
import { cn } from '@/lib/utils'
import type { WasteCategoryInfo } from '@/lib/wasteCatalog'

interface WasteStatusBadgeProps {
  category: WasteCategoryInfo
  className?: string
}

export function WasteStatusBadge({ category, className }: WasteStatusBadgeProps) {
  return (
    <Badge
      variant="outline"
      className={cn(
        'h-7 rounded-full px-2.5 text-xs font-semibold',
        category.statusBadgeClassName,
        className,
      )}
    >
      {category.disposalKind === 'hazardous' ? (
        <AlertTriangle className="size-3.5" aria-hidden="true" />
      ) : category.disposalKind === 'organic' ? (
        <Leaf className="size-3.5" aria-hidden="true" />
      ) : category.recyclable ? (
        <Recycle className="size-3.5" aria-hidden="true" />
      ) : (
        <Trash2 className="size-3.5" aria-hidden="true" />
      )}
      <span>{category.statusLabel}</span>
    </Badge>
  )
}
