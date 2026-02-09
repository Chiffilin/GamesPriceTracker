from sqlalchemy import ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class Watchlist(Base):
    __tablename__ = "watchlist"

    id: Mapped[int] = mapped_column(primary_key=True)

    user_id = mapped_column(ForeignKey("users.id"))
    game_id = mapped_column(ForeignKey("games.id"))

    user = relationship("User", back_populates="watchlist")
    game = relationship("Game", back_populates="watchlist_items")

    __table_args__ = (UniqueConstraint("user_id", "game_id"),)
