from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.exceptions.game import GameNotFoundError
from app.models.game import Game
from app.models.price import Price
from app.schemas.price import PriceCreate, PriceUpdate


class PriceRepository:
    def __init__(self, session: Session) -> None:
        """
        Repository for working with Price entities.

        Args:
            session: SQLAlchemy database session.
        """
        self._session = session

    def create(self, data: PriceCreate) -> Price:
        """
        Create and persist a new price record.

        Args:
            data: Data required to create a price.

        Returns:
            Persisted Price instance.
        """
        game = self._session.get(Game, data.game_id)
        if not game:
            raise GameNotFoundError(data.game_id)

        price = Price(
            game_id=data.game_id,
            store=data.store,
            value=data.value,
        )

        self._session.add(price)
        self._session.commit()
        self._session.refresh(price)
        return price

    def get_all(
        self,
        *,
        game_id: int | None = None,
        store: str | None = None,
        value: float | None = None,
        offset: int | None = 0,
        limit: int = 1,
    ) -> list[Price]:
        """
        Retrieve prices with optional filtering.

        Args:
            game: Filter by game name.
            store: Filter by store.
            currency: Filter by currency.
            limit: Maximum number of records.
            offset: Offset for the first record.

        Returns:
            List of matching Price objects.
            :param limit:
            :param offset:
            :param value:
            :param store:
            :param game_id:
        """
        stmt = select(Price)

        if game_id:
            stmt = stmt.where(Price.game_id == game_id)

        if store:
            stmt = stmt.where(Price.store == store)

        if value:
            stmt = stmt.where(Price.value == value)

        stmt = stmt.order_by(Price.created_at.desc())

        stmt = stmt.offset(offset)

        if limit is not None:
            stmt = stmt.limit(limit)

        return list(self._session.scalars(stmt).all())

    def update(
        self,
        price_id: int,
        data: PriceUpdate,
    ) -> Price | None:
        """
        Update a price record.

        Args:
            price_id: Price id to update.
            data: Data required to update a price.

        Returns:
            Updated Price instance.
        """
        stmt = select(Price).where(Price.id == price_id)
        db_price = self._session.scalar(stmt)

        if not db_price:
            return None

        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(db_price, field, value)

        self._session.commit()
        self._session.refresh(db_price)

        return db_price

    def delete(self, price_id: int) -> Price | None:
        """
        Delete a price record.

        Args:
            price_id: Price id to delete.

        Returns:
            Deleted Price instance.
        """
        db_price = self._session.get(Price, price_id)

        if db_price is None:
            return None

        self._session.delete(db_price)
        self._session.commit()

        return db_price

    def count(
        self,
        *,
        game_id: int | None = None,
        store: str | None = None,
        value: float | None = None,
    ) -> int:
        stmt = select(func.count()).select_from(Price)

        if game_id:
            stmt = stmt.where(Price.game == game_id)
        if store:
            stmt = stmt.where(Price.store == store)
        if value:
            stmt = stmt.where(Price.value == value)

        return self._session.scalar(stmt) or 0

    def get_last_for_game_store(self, game_id: int, store: str) -> Price | None:
        stmt = (
            select(Price)
            .where(
                Price.game_id == game_id,
                Price.store == store,
            )
            .order_by(Price.created_at.desc())
            .limit(1)
        )
        return self._session.execute(stmt).scalar_one_or_none()
