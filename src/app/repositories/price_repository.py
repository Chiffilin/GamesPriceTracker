from collections.abc import Sequence

from sqlalchemy.orm import Session

from app.models.price import Price


class PriceRepository:
    def __init__(self, session: Session) -> None:
        self._session = session

    def add(self, price: Price) -> None:
        with self._session.begin():
            self._session.add(price)

    def list(self) -> Sequence[Price]:
        return self._session.query(Price).all()
