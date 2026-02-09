from sqlalchemy import ForeignKey, Integer, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class Price(Base):
    __tablename__ = "prices"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    game_id = mapped_column(
        ForeignKey("games.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    store: Mapped[str] = mapped_column(index=True)
    value: Mapped[float] = mapped_column(Numeric(10, 2))

    game = relationship("Game", back_populates="prices")
