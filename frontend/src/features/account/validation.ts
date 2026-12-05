export const MIN_PASSWORD_LENGTH = 6
export const MAX_PASSWORD_BYTES = 72
export const MAX_FULL_NAME_LENGTH = 100

const EMAIL_PATTERN = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
const utf8Encoder = new TextEncoder()

export function getUtf8ByteLength(value: string): number {
  return utf8Encoder.encode(value).length
}

export interface LoginFieldErrors {
  email?: string
  password?: string
}

export interface RegisterFieldErrors {
  fullName?: string
  email?: string
  password?: string
  confirmPassword?: string
}

export function validateLoginFields(values: {
  email: string
  password: string
}): LoginFieldErrors {
  const errors: LoginFieldErrors = {}
  const trimmedEmail = values.email.trim()

  if (!trimmedEmail) {
    errors.email = 'Vui lòng nhập email.'
  } else if (!EMAIL_PATTERN.test(trimmedEmail)) {
    errors.email = 'Định dạng email không hợp lệ.'
  }

  if (values.password.length === 0) {
    errors.password = 'Vui lòng nhập mật khẩu.'
  }

  return errors
}

export function validateRegisterFields(values: {
  fullName: string
  email: string
  password: string
  confirmPassword: string
}): RegisterFieldErrors {
  const errors: RegisterFieldErrors = {}
  const trimmedName = values.fullName.trim()
  const trimmedEmail = values.email.trim()

  if (trimmedName.length > MAX_FULL_NAME_LENGTH) {
    errors.fullName = `Họ và tên tối đa ${MAX_FULL_NAME_LENGTH} ký tự.`
  }

  if (!trimmedEmail) {
    errors.email = 'Vui lòng nhập email.'
  } else if (!EMAIL_PATTERN.test(trimmedEmail)) {
    errors.email = 'Định dạng email không hợp lệ.'
  }

  if (values.password.length === 0) {
    errors.password = 'Vui lòng nhập mật khẩu.'
  } else if (values.password.length < MIN_PASSWORD_LENGTH) {
    errors.password = `Mật khẩu phải có ít nhất ${MIN_PASSWORD_LENGTH} ký tự.`
  } else if (getUtf8ByteLength(values.password) > MAX_PASSWORD_BYTES) {
    errors.password = `Mật khẩu không được vượt quá ${MAX_PASSWORD_BYTES} byte UTF-8.`
  }

  if (values.confirmPassword.length === 0) {
    errors.confirmPassword = 'Vui lòng nhập lại mật khẩu để xác nhận.'
  } else if (values.confirmPassword !== values.password) {
    errors.confirmPassword = 'Mật khẩu xác nhận không khớp.'
  }

  return errors
}
