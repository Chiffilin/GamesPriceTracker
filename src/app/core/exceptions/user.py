from app.core.exceptions.base import BusinessError


class UserNotAuthorized(BusinessError):
    status_code = 401
    error_code = "USER_NOT_AUTHORIZED"
    detail = "User not authorized"


class UserNotFoundError(BusinessError):
    status_code = 404
    error_code = "USER_NOT_FOUND"

    def __init__(self, user_id: int):
        super().__init__(f"User not found: id={user_id}")
