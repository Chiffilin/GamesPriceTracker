from datetime import datetime

from pydantic import BaseModel

from app.schemas.game import GameRead


class WatchlistBase(BaseModel):
    pass


class WatchlistAdd(WatchlistBase):
    game_id: int


class WatchlistRead(WatchlistBase):
    id: int
    game: GameRead
    created_at: datetime

    class Config:
        from_attributes = True
