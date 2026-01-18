from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.price import Price
from app.schemas.price import PriceCreate, PriceUpdate


class PriceRepository:
    def __init__(self, session: Session) -> None:
        self._session = session

    def create(self, data: PriceCreate) -> Price:
        db_price = Price(
            game=data.game,
            price=data.price,
            currency=data.currency,
            store=data.store,
        )
        self._session.add(db_price)
        self._session.commit()
        self._session.refresh(db_price)
        return db_price

    def get_all(
        self,
        *,
        game: str | None = None,
        store: str | None = None,
        currency: str | None = None,
        limit: int | None = None,
    ) -> Sequence[Price]:
        stmt = select(Price)

        if game:
            stmt = stmt.where(Price.game == game)

        if store:
            stmt = stmt.where(Price.store == store)

        if currency:
            stmt = stmt.where(Price.currency == currency)

        stmt = stmt.order_by(Price.created_at.desc())

        if limit:
            stmt = stmt.limit(limit)

        return self._session.scalars(stmt).all()

    def update(
        self,
        price_id: int,
        data: PriceUpdate,
    ) -> Price | None:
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
        db_price = self._session.get(Price, price_id)

        if db_price is None:
            return None

        self._session.delete(db_price)
        self._session.commit()

        return db_price
