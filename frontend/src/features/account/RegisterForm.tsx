import * as React from 'react'
import { ArrowRight, Loader2, UserPlus } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { AuthErrorAlert } from '@/features/account/AuthErrorAlert'
import { PasswordInput } from '@/features/account/PasswordInput'
import {
  MAX_FULL_NAME_LENGTH,
  validateRegisterFields,
  type RegisterFieldErrors,
} from '@/features/account/validation'
import { ApiError, registerUser, type AuthTokenResponse } from '@/lib/api'

interface RegisterFormProps {
  onSuccess: (response: AuthTokenResponse) => void
  onSwitchToLogin: (email: string) => void
}

export function RegisterForm({ onSuccess, onSwitchToLogin }: RegisterFormProps) {
  const [fullName, setFullName] = React.useState('')
  const [email, setEmail] = React.useState('')
  const [password, setPassword] = React.useState('')
  const [confirmPassword, setConfirmPassword] = React.useState('')
  const [fieldErrors, setFieldErrors] = React.useState<RegisterFieldErrors>({})
  const [submitError, setSubmitError] = React.useState<ApiError | null>(null)
  const [isSubmitting, setIsSubmitting] = React.useState(false)
  const abortRef = React.useRef<AbortController | null>(null)

  React.useEffect(() => {
    return () => abortRef.current?.abort()
  }, [])

  const handleSubmit = async (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault()
    if (isSubmitting) return

    const errors = validateRegisterFields({ fullName, email, password, confirmPassword })
    if (errors.fullName || errors.email || errors.password || errors.confirmPassword) {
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
      const response = await registerUser(
        { email, password, full_name: fullName },
        controller.signal,
      )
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
              detail: 'Unexpected register error',
              userMessage: 'Không thể tạo tài khoản lúc này. Vui lòng thử lại.',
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
          title="Đăng ký thất bại"
          status={submitError.status}
          message={submitError.userMessage}
          action={
            submitError.status === 409 ? (
              <Button
                type="button"
                size="sm"
                variant="outline"
                onClick={() => onSwitchToLogin(email.trim())}
                className="w-full border-destructive/30 bg-card text-destructive hover:bg-destructive/10"
              >
                <span>Chuyển sang Đăng nhập</span>
                <ArrowRight className="size-3.5" aria-hidden="true" />
              </Button>
            ) : undefined
          }
        />
      )}

      <div className="space-y-1.5">
        <label htmlFor="register-name" className="text-sm font-semibold text-foreground">
          Họ và tên <span className="font-normal text-muted-foreground">(tùy chọn)</span>
        </label>
        <Input
          id="register-name"
          type="text"
          autoComplete="name"
          maxLength={MAX_FULL_NAME_LENGTH}
          placeholder="Nguyễn Văn A"
          value={fullName}
          disabled={isSubmitting}
          aria-invalid={Boolean(fieldErrors.fullName)}
          aria-describedby={fieldErrors.fullName ? 'register-name-error' : undefined}
          onChange={(event) => {
            setFullName(event.target.value)
            if (fieldErrors.fullName) setFieldErrors((prev) => ({ ...prev, fullName: undefined }))
            if (submitError) setSubmitError(null)
          }}
        />
        {fieldErrors.fullName && (
          <p id="register-name-error" className="text-xs font-medium text-destructive">
            {fieldErrors.fullName}
          </p>
        )}
      </div>

      <div className="space-y-1.5">
        <label htmlFor="register-email" className="text-sm font-semibold text-foreground">
          Email
        </label>
        <Input
          id="register-email"
          type="email"
          autoComplete="email"
          placeholder="ban@example.com"
          value={email}
          disabled={isSubmitting}
          aria-invalid={Boolean(fieldErrors.email)}
          aria-describedby={fieldErrors.email ? 'register-email-error' : undefined}
          onChange={(event) => {
            setEmail(event.target.value)
            if (fieldErrors.email) setFieldErrors((prev) => ({ ...prev, email: undefined }))
            if (submitError) setSubmitError(null)
          }}
        />
        {fieldErrors.email && (
          <p id="register-email-error" className="text-xs font-medium text-destructive">
            {fieldErrors.email}
          </p>
        )}
      </div>

      <div className="space-y-1.5">
        <label htmlFor="register-password" className="text-sm font-semibold text-foreground">
          Mật khẩu
        </label>
        <PasswordInput
          id="register-password"
          autoComplete="new-password"
          placeholder="Tối thiểu 6 ký tự"
          toggleLabel="Hiện hoặc ẩn mật khẩu đăng ký"
          value={password}
          disabled={isSubmitting}
          aria-invalid={Boolean(fieldErrors.password)}
          aria-describedby={
            fieldErrors.password ? 'register-password-error' : 'register-password-helper'
          }
          onChange={(event) => {
            setPassword(event.target.value)
            if (fieldErrors.password) setFieldErrors((prev) => ({ ...prev, password: undefined }))
            if (submitError) setSubmitError(null)
          }}
        />
        {fieldErrors.password ? (
          <p id="register-password-error" className="text-xs font-medium text-destructive">
            {fieldErrors.password}
          </p>
        ) : (
          <p id="register-password-helper" className="text-xs text-muted-foreground">
            Tối thiểu 6 ký tự (tối đa 72 byte UTF-8).
          </p>
        )}
      </div>

      <div className="space-y-1.5">
        <label htmlFor="register-confirm-password" className="text-sm font-semibold text-foreground">
          Xác nhận mật khẩu
        </label>
        <PasswordInput
          id="register-confirm-password"
          autoComplete="new-password"
          placeholder="Nhập lại mật khẩu"
          toggleLabel="Hiện hoặc ẩn mật khẩu xác nhận"
          value={confirmPassword}
          disabled={isSubmitting}
          aria-invalid={Boolean(fieldErrors.confirmPassword)}
          aria-describedby={
            fieldErrors.confirmPassword ? 'register-confirm-error' : undefined
          }
          onChange={(event) => {
            setConfirmPassword(event.target.value)
            if (fieldErrors.confirmPassword) {
              setFieldErrors((prev) => ({ ...prev, confirmPassword: undefined }))
            }
            if (submitError) setSubmitError(null)
          }}
        />
        {fieldErrors.confirmPassword && (
          <p id="register-confirm-error" className="text-xs font-medium text-destructive">
            {fieldErrors.confirmPassword}
          </p>
        )}
      </div>

      <Button type="submit" className="w-full" disabled={isSubmitting}>
        {isSubmitting ? (
          <Loader2 className="size-4 animate-spin" aria-hidden="true" />
        ) : (
          <UserPlus className="size-4" aria-hidden="true" />
        )}
        <span>{isSubmitting ? 'Đang tạo tài khoản...' : 'Tạo tài khoản'}</span>
      </Button>
    </form>
  )
}
