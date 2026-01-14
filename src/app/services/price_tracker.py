from collections.abc import Sequence
from datetime import UTC, datetime

from app.models.price import Price
from app.repositories.price_repository import PriceRepository


class PriceTrackerService:
    def __init__(self, repository: PriceRepository) -> None:
        self._repository = repository

    def add_price(self, game: str, price: float) -> None:
        entity = Price(
            game = game,
            price = price,
            created_at = datetime.now(UTC)
        )
        self._repository.add(entity)

    def get_history(self) -> Sequence[Price]:
        return list(self._repository.list())
