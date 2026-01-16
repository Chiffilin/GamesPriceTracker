from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.price import Price
from app.schemas.price import PriceCreate


class PriceRepository:
    def __init__(self, session: Session) -> None:
        self._session = session

    def create(self, data: PriceCreate) -> Price:
        db_price = Price(
            game = data.game,
            price = data.price
        )
        self._session.add(db_price)
        self._session.commit()
        self._session.refresh(db_price)
        return db_price

    def get_all(self) -> Sequence[Price]:
        stmt = select(Price).order_by(Price.created_at.desc())
        prices = self._session.scalars(stmt).all()
        return prices
