from datetime import datetime

from pydantic import BaseModel


class PriceCreate(BaseModel):
    game: str
    price: float
    currency: str
    store: str


class PriceUpdate(BaseModel):
    price: float | None = None
    currency: str | None = None
    store: str | None = None


class PriceRead(BaseModel):
    id: int
    game: str
    price: float
    currency: str
    store: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
