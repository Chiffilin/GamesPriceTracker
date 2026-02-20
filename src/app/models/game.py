"""Database models for games."""
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql.sqltypes import Float

from app.models.base import Base


class Game(Base):
    """Game model from store.

    Attributes:
        id: Internal ID
        title: Game title
        external_id: Store ID (Steam App ID)
        last_discount_percent: Last discount
        last_price: Last price
        currency: Currency
    """
    __tablename__ = "games"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)

    external_id: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    last_discount_percent: Mapped[float] = mapped_column(Float, default=0.0)
    last_price: Mapped[float] = mapped_column(Float, nullable=True)
    currency: Mapped[str] = mapped_column(String(10), nullable=True)

    watchlist_items = relationship("Watchlist", back_populates="game")
    prices = relationship(
        "Price",
        back_populates="game",
        cascade="all, delete-orphan",
        order_by="desc(Price.created_at)",
    )

    # @property
    # def last_price(self) -> float | None:
    #     if not self.prices:
    #         return None
    #     return float(self.prices[0].value)
