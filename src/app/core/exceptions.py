class PriceServiceError(RuntimeError):
    """Base error for price service."""

    http_status: int = 400


class PriceNotFoundError(PriceServiceError):
    """Raised when price entry is not found."""

    http_status = 404

    def __init__(self, price_id: int) -> None:
        super().__init__(f"Price with id={price_id} not found")
        self.price_id = price_id


class PriceCreateError(PriceServiceError):
    """Raised when price creation fails."""


class PriceUpdateError(PriceServiceError):
    """Raised when price update fails."""


class PriceDeleteError(PriceServiceError):
    """Raised when price deletion fails."""


class PriceReadError(PriceServiceError):
    """Raised when price history retrieval fails."""
