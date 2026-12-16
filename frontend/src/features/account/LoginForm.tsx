import * as React from 'react'
import { Loader2, LogIn } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { AuthErrorAlert } from '@/features/account/AuthErrorAlert'
import { PasswordInput } from '@/features/account/PasswordInput'
import { validateLoginFields, type LoginFieldErrors } from '@/features/account/validation'
import { ApiError, loginUser, type AuthTokenResponse } from '@/lib/api'

interface LoginFormProps {
  initialEmail?: string
  onSuccess: (response: AuthTokenResponse) => void
}

export function LoginForm({ initialEmail = '', onSuccess }: LoginFormProps) {
  const [email, setEmail] = React.useState(initialEmail)
  const [password, setPassword] = React.useState('')
  const [fieldErrors, setFieldErrors] = React.useState<LoginFieldErrors>({})
  const [submitError, setSubmitError] = React.useState<ApiError | null>(null)
  const [isSubmitting, setIsSubmitting] = React.useState(false)
  const abortRef = React.useRef<AbortController | null>(null)

  React.useEffect(() => {
    return () => abortRef.current?.abort()
  }, [])

  const handleSubmit = async (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault()
    if (isSubmitting) return

    const errors = validateLoginFields({ email, password })
    if (errors.email || errors.password) {
      setFieldErrors(errors)
      setSubmitError(null)
      return
    }

    setFieldErrors({})
    setSubmitError(null)
    setIsSubmitting(true)

    abortRef.current?.abort()
    const controller = new AbortController()
    abortRef.current = controller

    try {
      const response = await loginUser({ email, password }, controller.signal)
      if (!controller.signal.aborted) {
        onSuccess(response)
      }
    } catch (error) {
      if (controller.signal.aborted) return
      setSubmitError(
        error instanceof ApiError
          ? error
          : new ApiError({
              status: 500,
              detail: 'Unexpected login error',
              userMessage: 'Không thể đăng nhập lúc này. Vui lòng thử lại.',
            }),
      )
    } finally {
      if (!controller.signal.aborted) {
        setIsSubmitting(false)
      }
    }
  }

  return (
    <form className="space-y-4" onSubmit={handleSubmit} noValidate>
      {submitError && (
        <AuthErrorAlert
          title="Đăng nhập thất bại"
          status={submitError.status}
          message={submitError.userMessage}
        />
      )}

      <div className="space-y-1.5">
        <label htmlFor="login-email" className="text-sm font-semibold text-foreground">
          Email
        </label>
        <Input
          id="login-email"
          type="email"
          autoComplete="email"
          placeholder="ban@example.com"
          value={email}
          disabled={isSubmitting}
          aria-invalid={Boolean(fieldErrors.email)}
          aria-describedby={fieldErrors.email ? 'login-email-error' : undefined}
          onChange={(event) => {
            setEmail(event.target.value)
            if (fieldErrors.email) {
              setFieldErrors((prev) => ({ ...prev, email: undefined }))
            }
            if (submitError) setSubmitError(null)
          }}
        />
        {fieldErrors.email && (
          <p id="login-email-error" className="text-xs font-medium text-destructive">
            {fieldErrors.email}
          </p>
        )}
      </div>

      <div className="space-y-1.5">
        <label htmlFor="login-password" className="text-sm font-semibold text-foreground">
          Mật khẩu
        </label>
        <PasswordInput
          id="login-password"
          autoComplete="current-password"
          placeholder="Nhập mật khẩu"
          toggleLabel="Hiện hoặc ẩn mật khẩu đăng nhập"
          value={password}
          disabled={isSubmitting}
          aria-invalid={Boolean(fieldErrors.password)}
          aria-describedby={fieldErrors.password ? 'login-password-error' : undefined}
          onChange={(event) => {
            setPassword(event.target.value)
            if (fieldErrors.password) {
              setFieldErrors((prev) => ({ ...prev, password: undefined }))
            }
            if (submitError) setSubmitError(null)
          }}
        />
        {fieldErrors.password && (
          <p id="login-password-error" className="text-xs font-medium text-destructive">
            {fieldErrors.password}
          </p>
        )}
      </div>

      <Button type="submit" className="w-full" disabled={isSubmitting}>
        {isSubmitting ? (
          <Loader2 className="size-4 animate-spin" aria-hidden="true" />
        ) : (
          <LogIn className="size-4" aria-hidden="true" />
        )}
        <span>{isSubmitting ? 'Đang đăng nhập...' : 'Đăng nhập'}</span>
      </Button>
    </form>
  )
}
