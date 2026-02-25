from app.core.exceptions.base import BusinessError


class InvalidCredentialsError(BusinessError):
    status_code = 401
    error_code = "AUTH_INVALID_CREDENTIALS"
    detail = "Invalid email or password"


class UserAlreadyExistsError(BusinessError):
    status_code = 409
    error_code = "AUTH_USER_EXISTS"
    detail = "User already exists"
