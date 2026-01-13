from collections.abc import Sequence

from sqlalchemy.orm import Session

from app.models.price import Price


class PriceRepository:
    def __init__(self, session: Session) -> None:
        self._session = session

    def add(self, price: Price) -> None:
        self._session.add(price)
        self._session.commit()

    def get_all(self) -> Sequence[Price]:
        return self._session.query(Price).all()
