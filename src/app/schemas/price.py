from datetime import datetime

from pydantic import BaseModel


class PriceCreate(BaseModel):
    game: str
    price: float


class PriceRead(BaseModel):
    id: int
    game: str
    price: float
    created_at: datetime

    class Config:
        from_attributes = True
