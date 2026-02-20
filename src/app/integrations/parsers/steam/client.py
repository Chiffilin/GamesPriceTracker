# infrastructure/steam/client.py
import time
from typing import Any

import httpx


class SteamClient:
    BASE_URL = "https://store.steampowered.com/api/appdetails"
    RATE_LIMIT_DELAY = 1.5

    def __init__(self, country: str = "UA", currency: str = "UAH") -> None:
        self.country = country
        self.currency = currency
        self._last_request_time = 0.0

    def _rate_limit(self) -> None:
        elapsed = time.time() - self._last_request_time
        if elapsed < self.RATE_LIMIT_DELAY:
            time.sleep(self.RATE_LIMIT_DELAY - elapsed)
        self._last_request_time = time.time()

    def fetch_games(self, page: int = 1, page_size: int = 50) -> dict[str, Any]:
        self._rate_limit()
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
        self._rate_limit()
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
