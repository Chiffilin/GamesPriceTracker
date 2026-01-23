from sqlalchemy.orm import Session

from app.models.watchlist import Watchlist


class WatchlistService:
    def __init__(self, db: Session):
        self.db = db

    def add_game(self, user_id: int, game: str) -> Watchlist:
        watch = Watchlist(
            user_id=user_id,
            game=game,
        )
        self.db.add(watch)
        self.db.commit()
        self.db.refresh(watch)
        return watch

    def get_user_watchlist(self, user_id: int) -> list[Watchlist]:
        return self.db.query(Watchlist).filter(Watchlist.user_id == user_id).all()
