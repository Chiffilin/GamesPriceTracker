# app/schemas/game.py
from pydantic import BaseModel


class GameCreate(BaseModel):
    title: str
    price: float


class GameRead(BaseModel):
    id: int
    title: str
    last_price: float | None

    class Config:
        from_attributes = True
