from app.core.exceptions.base import BusinessError


class PriceServiceError(BusinessError):
    status_code = 500
    error_code = "PRICE_SERVICE_ERROR"
    detail = "Price service error"


class PriceCreateError(PriceServiceError):
    status_code = 400
    error_code = "PRICE_CREATE_FAILED"
    detail = "Failed to create price"


class PriceReadError(PriceServiceError):
    status_code = 500
    error_code = "PRICE_READ_FAILED"
    detail = "Failed to read prices"


class PriceUpdateError(PriceServiceError):
    status_code = 400
    error_code = "PRICE_UPDATE_FAILED"
    detail = "Failed to update price"


class PriceDeleteError(PriceServiceError):
    status_code = 400
    error_code = "PRICE_DELETE_FAILED"
    detail = "Failed to delete price"


class PriceNotFoundError(PriceServiceError):
    status_code = 404
    error_code = "PRICE_NOT_FOUND"
    detail = "Price not found"

    def __init__(self, price_id: int):
        super().__init__(f"Price not found: id={price_id}")
