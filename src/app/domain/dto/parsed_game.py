# app/domain/dto/game.py
from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True, slots=True)
class ParsedGame:
    external_id: str
    title: str
    price: Decimal
    discount_percent: int | None
    original_price: Decimal | None
    currency: str
    store: str
    url: str
