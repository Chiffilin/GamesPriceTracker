from collections.abc import Sequence

from fastapi import HTTPException, status

from app.models.price import Price
from app.repositories.price_repository import PriceRepository
from app.schemas.price import PriceCreate, PriceUpdate


class PriceTrackerService:
    def __init__(self, repository: PriceRepository) -> None:
        self._repository = repository

    def add_price(self, data: PriceCreate) -> Price:
        return self._repository.create(data)

    def get_history(
        self,
        *,
        game: str | None = None,
        store: str | None = None,
        currency: str | None = None,
        limit: int | None = None,
    ) -> Sequence[Price]:
        return self._repository.get_all(
            game=game,
            store=store,
            currency=currency,
            limit=limit,
        )

    def update_price(self, price_id: int, data: PriceUpdate) -> Price:
        price = self._repository.update(price_id, data)

        if price is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Price not found",
            )

        return price

    def delete_price(self, price_id: int) -> Price:
        price = self._repository.delete(price_id)

        if price is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Price not found",
            )

        return price
