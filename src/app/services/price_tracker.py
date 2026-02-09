import logging

from app.core.exceptions.base import BusinessError
from app.core.exceptions.price import (
    PriceCreateError,
    PriceDeleteError,
    PriceNotFoundError,
    PriceReadError,
    PriceUpdateError,
)
from app.models.price import Price
from app.repositories.price_repository import PriceRepository
from app.schemas.price import PriceCreate, PriceUpdate

logger = logging.getLogger(__name__)


class PriceTrackerService:
    def __init__(self, repository: PriceRepository) -> None:
        """
        Service layer for price tracking business logic.
        """
        self._repository = repository

    def add_price(self, data: PriceCreate) -> Price:
        logger.info(
            "Adding price: game=%s, store=%s, price=%s",
            data.game_id,
            data.store,
            data.value,
        )

        try:
            last_price = self._repository.get_last_for_game_store(
                game_id=data.game_id,
                store=data.store,
            )

            if last_price and last_price.value == data.value:
                raise PriceCreateError("Price did not change")

            return self._repository.create(data)

        except BusinessError:
            raise

        except Exception as err:
            logger.exception("Unexpected error while adding price")
            raise PriceCreateError() from err

    def get_history(
        self,
        *,
        game_id: int | None = None,
        store: str | None = None,
        value: float | None = None,
        offset: int | None = None,
        limit: int = 10,
    ) -> tuple[list[Price], int]:
        try:
            items = self._repository.get_all(
                game_id=game_id,
                store=store,
                value=value,
                offset=offset,
                limit=limit,
            )

            total = self._repository.count(
                game_id=game_id,
                store=store,
                value=value,
            )

            return items, total

        except Exception as err:
            logger.exception("Failed to fetch price history")
            raise PriceReadError() from err

    def update_price(self, price_id: int, data: PriceUpdate) -> Price:
        logger.info("Updating price id=%s", price_id)

        try:
            price = self._repository.update(price_id, data)
        except Exception as err:
            logger.exception("Database error while updating price")
            raise PriceUpdateError() from err

        if not price:
            raise PriceNotFoundError(price_id)

        return price

    def delete_price(self, price_id: int) -> Price:
        logger.info("Deleting price with id=%s", price_id)

        try:
            price = self._repository.delete(price_id)
        except Exception as err:
            logger.exception("Failed to delete price")
            raise PriceDeleteError() from err

        if not price:
            raise PriceNotFoundError(price_id)

        return price
