"""DTO for parsed game data from external sources."""
from dataclasses import dataclass
from decimal import Decimal


@dataclass
class ParsedGame:
    """Parsed game data from store API."""

    external_id: str
    title: str
    price: Decimal
    currency: str
    original_price: Decimal | None = None
    discount_percent: int | None = None
    store: str = "steam"
    url: str = ""
