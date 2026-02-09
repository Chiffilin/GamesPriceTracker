# app/models/game.py

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class Game(Base):
    __tablename__ = "games"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)

    watchlist_items = relationship("Watchlist", back_populates="game")
    prices = relationship(
        "Price",
        back_populates="game",
        cascade="all, delete-orphan",
        order_by="desc(Price.created_at)",
    )

    @property
    def last_price(self) -> float | None:
        if not self.prices:
            return None
        return float(self.prices[0].value)
