import { BarChart3, ScanLine, User, type LucideIcon } from 'lucide-react'

export interface NavItem {
  to: string
  label: string
  shortLabel: string
  icon: LucideIcon
  end?: boolean
}

export const NAV_ITEMS: readonly NavItem[] = [
  {
    to: '/',
    label: 'Trang chủ',
    shortLabel: 'Trang chủ',
    icon: ScanLine,
    end: true,
  },
  {
    to: '/management',
    label: 'Quản lý',
    shortLabel: 'Quản lý',
    icon: BarChart3,
  },
  {
    to: '/account',
    label: 'Tài khoản',
    shortLabel: 'Tài khoản',
    icon: User,
  },
] as const
