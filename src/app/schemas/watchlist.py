from datetime import datetime

from pydantic import BaseModel


class WatchlistBase(BaseModel):
    game: str


class WatchlistCreate(WatchlistBase):
    pass


class WatchlistRead(WatchlistBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
