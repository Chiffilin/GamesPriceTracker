from app.core.exceptions.base import BusinessError


class UserNotAuthorized(BusinessError):
    status_code = 401
    error_code = "user_not_authorized"


class UserNotFoundError(BusinessError):
    status_code = 404
    error_code = "USER_404"

    def __init__(self, user_id: int):
        super().__init__(f"User not found: id={user_id}")
