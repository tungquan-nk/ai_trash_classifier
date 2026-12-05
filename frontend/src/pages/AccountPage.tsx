import * as React from 'react'
import { LogIn, ShieldCheck, UserPlus } from 'lucide-react'
import { toast } from 'sonner'
import { Badge } from '@/components/ui/badge'
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from '@/components/ui/card'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { LoginForm } from '@/features/account/LoginForm'
import { ProfileCard } from '@/features/account/ProfileCard'
import { RegisterForm } from '@/features/account/RegisterForm'
import type { AuthTokenResponse } from '@/lib/api'
import { useAuth } from '@/lib/auth-context'

type AuthTab = 'login' | 'register'

export function AccountPage() {
  const { user, isAuthenticated, isLoading, setSession, clearSession } = useAuth()
  const [activeTab, setActiveTab] = React.useState<AuthTab>('login')
  const [prefilledEmail, setPrefilledEmail] = React.useState('')
  const [loginFormKey, setLoginFormKey] = React.useState(0)

  const handleAuthSuccess = (mode: AuthTab) => (response: AuthTokenResponse) => {
    setSession(response.access_token, response.user)
    setPrefilledEmail('')
    toast.success(
      mode === 'login'
        ? 'Đăng nhập thành công. Phiên Tài khoản đã sẵn sàng.'
        : 'Tạo tài khoản thành công. Chào mừng bạn đến với EcoSort AI!',
    )
  }

  const handleSwitchToLogin = (email: string) => {
    setPrefilledEmail(email)
    setLoginFormKey((prev) => prev + 1)
    setActiveTab('login')
  }

  const handleLogout = () => {
    clearSession()
    setPrefilledEmail('')
    setLoginFormKey((prev) => prev + 1)
    setActiveTab('login')
    toast.info('Đã đăng xuất. Bạn đã quay về Chế độ Khách.')
  }

  return (
    <div className="mx-auto max-w-md space-y-6">
      <section className="space-y-1.5 text-center">
        <Badge className="bg-primary-light text-primary-dark">Tài khoản EcoSort AI</Badge>
        <h1 className="text-2xl font-bold tracking-tight text-foreground sm:text-3xl">
          {isAuthenticated ? 'Hồ sơ của bạn' : 'Tài khoản của bạn'}
        </h1>
        <p className="text-sm text-muted-foreground">
          {isAuthenticated
            ? 'Quản lý thông tin phiên đăng nhập và truy cập dữ liệu phân loại rác của riêng bạn.'
            : 'Đăng nhập hoặc đăng ký để lưu lịch sử phân loại và theo dõi giỏ ve chai theo tài khoản riêng.'}
        </p>
      </section>

      {isLoading ? (
        <Card
          role="status"
          aria-busy="true"
          aria-label="Đang kiểm tra trạng thái đăng nhập"
        >
          <CardHeader className="space-y-2 pb-4">
            <div className="h-5 w-44 animate-pulse rounded-md bg-muted" />
            <div className="h-4 w-full animate-pulse rounded-md bg-muted" />
          </CardHeader>
          <CardContent className="space-y-3">
            <div className="h-11 w-full animate-pulse rounded-xl bg-muted" />
            <div className="h-11 w-full animate-pulse rounded-xl bg-muted" />
            <div className="h-11 w-full animate-pulse rounded-xl bg-muted" />
          </CardContent>
        </Card>
      ) : isAuthenticated && user ? (
        <ProfileCard user={user} onLogout={handleLogout} />
      ) : (
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2 text-base font-bold">
              <ShieldCheck className="size-4 text-primary-dark" aria-hidden="true" />
              <span>Xác thực người dùng</span>
            </CardTitle>
            <CardDescription>
              Dữ liệu tài khoản được tách riêng — phiên quét tạm ở Chế độ Khách sẽ không tự đồng bộ khi đăng nhập.
            </CardDescription>
          </CardHeader>

          <CardContent>
            <Tabs
              value={activeTab}
              onValueChange={(value) => {
                if (value === 'login' || value === 'register') {
                  setActiveTab(value)
                }
              }}
              className="w-full"
            >
              <TabsList className="grid h-13 w-full grid-cols-2 rounded-xl bg-muted p-1 sm:h-11">
                <TabsTrigger value="login" className="rounded-lg font-semibold">
                  <LogIn className="size-4" aria-hidden="true" />
                  <span>Đăng nhập</span>
                </TabsTrigger>
                <TabsTrigger value="register" className="rounded-lg font-semibold">
                  <UserPlus className="size-4" aria-hidden="true" />
                  <span>Đăng ký</span>
                </TabsTrigger>
              </TabsList>

              <TabsContent value="login" className="mt-5">
                <LoginForm
                  key={loginFormKey}
                  initialEmail={prefilledEmail}
                  onSuccess={handleAuthSuccess('login')}
                />
              </TabsContent>

              <TabsContent value="register" className="mt-5">
                <RegisterForm
                  onSuccess={handleAuthSuccess('register')}
                  onSwitchToLogin={handleSwitchToLogin}
                />
              </TabsContent>
            </Tabs>
          </CardContent>
        </Card>
      )}
    </div>
  )
}
