from collections.abc import Sequence

from app.models.price import Price
from app.repositories.price_repository import PriceRepository
from app.schemas.price import PriceCreate


class PriceTrackerService:
    def __init__(self, repository: PriceRepository) -> None:
        self._repository = repository

    def add_price(self, data: PriceCreate) -> Price:
        return self._repository.create(data)


    def get_history(self) -> Sequence[Price]:
        return self._repository.get_all()
