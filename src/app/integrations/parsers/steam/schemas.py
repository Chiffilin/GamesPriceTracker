# infrastructure/steam/schema.py
from typing import TypedDict


class SteamPrice(TypedDict, total=False):
    final: int
    currency: str


class SteamItem(TypedDict):
    id: int
    name: str
    price: SteamPrice | None


class SteamSearchResponse(TypedDict):
    items: list[SteamItem]
