# app/schemas/game.py
from pydantic import BaseModel


class GameCreate(BaseModel):
    title: str
    price: float


class GameRead(BaseModel):
    id: int
    title: str

    external_id: str  # Game ID in Steam
    last_discount_percent: int = 0  # Last known discount
    last_price: float = 0.0  # Last price
    currency: str = "USD"  # Currency

    class Config:
        from_attributes = True
