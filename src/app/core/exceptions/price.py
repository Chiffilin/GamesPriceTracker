from app.core.exceptions.base import BusinessError


class PriceServiceError(BusinessError):
    error_code = "PRICE_001"
    detail = "Price service error"


class PriceCreateError(PriceServiceError):
    error_code = "PRICE_002"
    detail = "Failed to create price"


class PriceReadError(PriceServiceError):
    error_code = "PRICE_003"
    detail = "Failed to read prices"


class PriceUpdateError(PriceServiceError):
    error_code = "PRICE_004"
    detail = "Failed to update price"


class PriceDeleteError(PriceServiceError):
    error_code = "PRICE_005"
    detail = "Failed to delete price"


class PriceNotFoundError(PriceServiceError):
    status_code = 404
    error_code = "PRICE_404"

    def __init__(self, price_id: int):
        super().__init__(f"Price not found: id={price_id}")
