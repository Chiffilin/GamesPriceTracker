from datetime import datetime

from pydantic import BaseModel


class PriceBase(BaseModel):
    store: str
    value: float


class PriceCreate(PriceBase):
    game_id: int


class PriceUpdate(BaseModel):
    store: str | None = None
    value: float | None = None


class PriceRead(PriceBase):
    id: int
    game_id: int
    created_at: datetime

    class Config:
        from_attributes = True
