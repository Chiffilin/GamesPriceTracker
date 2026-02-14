# infrastructure/steam/client.py
from typing import Any

import httpx


class SteamClient:
    BASE_URL = "https://store.steampowered.com/api/appdetails"

    def __init__(self, country: str = "UA", currency: str = "UAH") -> None:
        self.country = country
        self.currency = currency

    def fetch_games(self, page: int = 1, page_size: int = 50) -> dict[str, Any]:
        params = {
            "cc": self.country,
            "l": "english",
            "currency": self.currency,
            "page": page,
            "page_size": page_size,
        }

        response = httpx.get(self.BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        data: dict[str, Any] = response.json()
        return data

    def fetch_by_id(self, app_id: int | str) -> dict[str, Any]:
        app_id = str(app_id).strip()

        params = {
            "appids": app_id,
            "cc": self.country,
            "l": "english",
            "currency": self.currency,
        }

        response = httpx.get(self.BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        data: dict[str, Any] = response.json()
        return data
