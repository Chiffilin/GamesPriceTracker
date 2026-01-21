import logging

from app.core.exceptions import (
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
        """
        Add a new price entry.
        """
        logger.info(
            "Adding price: game=%s, store=%s, price=%s %s",
            data.game,
            data.store,
            data.price,
            data.currency,
        )
        try:
            return self._repository.create(data)
        except Exception as err:
            logger.exception("Failed to add price")
            raise PriceCreateError("Failed to add price") from err

    def get_history(
        self,
        *,
        game: str | None = None,
        store: str | None = None,
        currency: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
    ) -> tuple[list[Price], int]:
        """
        Get price history with optional filters.
        """
        try:
            items = self._repository.get_all(
                game=game,
                store=store,
                currency=currency,
                offset=offset,
                limit=limit,
            )

            total = self._repository.count(
                game=game,
                store=store,
                currency=currency,
            )

            return items, total
        except Exception as err:
            logger.exception(
                "Failed to fetch price history: game=%s store=%s currency=%s limit=%s",
                game,
                store,
                currency,
                limit,
                offset,
            )
            raise PriceReadError("Failed to fetch price history") from err

    def update_price(self, price_id: int, data: PriceUpdate) -> Price:
        """
        Update a price entry.
        """
        logger.info("Updating price id=%s", price_id)

        try:
            price = self._repository.update(price_id, data)
        except Exception as err:
            logger.exception("Database error while updating price")
            raise PriceUpdateError() from err

        if not price:
            logger.warning("Price not found: id=%s", price_id)
            raise PriceNotFoundError(price_id)

        return price

    def delete_price(self, price_id: int) -> Price:
        """
        Delete a price entry.
        """
        logger.info("Deleting price with id=%s", price_id)

        try:
            price = self._repository.delete(price_id)
        except Exception as err:
            logger.exception("Failed to delete price: id=%s", price_id)
            raise PriceDeleteError(f"Failed to delete price id={price_id}") from err

        if not price:
            logger.warning("Price not found: id=%s", price_id)
            raise PriceNotFoundError(price_id)

        return price
