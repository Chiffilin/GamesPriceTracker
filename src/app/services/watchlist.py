from collections.abc import Sequence
from sqlite3 import IntegrityError

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.exceptions.game import GameNotFoundError
from app.core.exceptions.watchlist import WatchlistItemAlreadyExists, WatchlistItemNotFound
from app.models.game import Game
from app.models.user import User
from app.models.watchlist import Watchlist


class WatchlistService:
    def __init__(self, db: Session):
        self.db = db

    def add_game(self, user: User, game_id: int) -> Watchlist:
        game = self.db.get(Game, game_id)

        if not game:
            raise GameNotFoundError(game_id=game_id)

        exists = self.db.scalar(
            select(Watchlist).where(
                Watchlist.user_id == user.id,
                Watchlist.game_id == game_id,
            )
        )
        if exists:
            raise WatchlistItemAlreadyExists(game_id=game_id)

        item = Watchlist(user_id=user.id, game_id=game_id)

        try:
            self.db.add(item)
            self.db.commit()
        except IntegrityError as err:
            self.db.rollback()
            raise WatchlistItemNotFound(game_id=game_id) from err

        self.db.refresh(item)

        return item

    def get_all(self, user: User) -> Sequence[Watchlist]:
        return self.db.scalars(select(Watchlist).where(Watchlist.user_id == user.id)).all()

    def remove(self, user: User, game_id: int) -> None:
        item = self.db.scalar(
            select(Watchlist).where(
                Watchlist.user_id == user.id,
                Watchlist.game_id == game_id,
            )
        )
        if not item:
            raise WatchlistItemNotFound(game_id=game_id)

        self.db.delete(item)
        self.db.commit()
