from datetime import datetime

from pydantic import BaseModel, Field

from app.schemas.game import GameRead


class WatchlistBase(BaseModel):
    pass


class WatchlistAdd(WatchlistBase):
    steam_app_id: str = Field(..., description="Steam App ID (external_id)")


class WatchlistRead(WatchlistBase):
    id: int
    game: GameRead
    created_at: datetime

    class Config:
        from_attributes = True
