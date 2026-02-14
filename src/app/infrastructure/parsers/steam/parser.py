# infrastructure/steam/parser.py

from collections.abc import Iterable
from decimal import Decimal

from app.domain.dto.parsed_game import ParsedGame
from app.infrastructure.parsers.base import BaseParser
from app.infrastructure.parsers.steam.client import SteamClient


class SteamParser(BaseParser):
    def __init__(self, client: SteamClient) -> None:
        self.client = client

    def _build_domain(
        self,
        app_id: str,
        name: str,
        price: Decimal,
        currency: str,
        original_price: Decimal | None = None,
        discount_percent: int | None = None,
    ) -> ParsedGame:
        return ParsedGame(
            external_id=app_id,
            title=name,
            price=price,
            currency=currency,
            original_price=original_price,
            discount_percent=discount_percent,
            store="steam",
            url=f"https://store.steampowered.com/app/{app_id}",
        )

    # --- для storesearch ---
    def parse(self) -> Iterable[ParsedGame]:
        response = self.client.fetch_games()
        items = response.get("items", [])

        for item in items:
            price_data = item.get("price")

            if not price_data:
                price = Decimal("0.00")
                currency = self.client.country
            else:
                price = Decimal(price_data["final"]) / 100
                currency = price_data["currency"]

            yield self._build_domain(
                app_id=str(item["id"]),
                name=item["name"],
                price=price,
                currency=currency,
            )

    # --- для обновления конкретной игры ---
    def parse_single(self, app_id: int | str) -> ParsedGame | None:
        app_id = str(app_id).strip()

        response = self.client.fetch_by_id(app_id)
        app_data = response.get(app_id)

        if not app_data or not app_data.get("success"):
            return None

        data = app_data["data"]

        # Бесплатная игра
        if data.get("is_free"):
            return self._build_domain(
                app_id=app_id,
                name=data["name"],
                price=Decimal("0.00"),
                currency=self.client.country,
            )

        price_info = data.get("price_overview")
        if not price_info:
            return None

        price = Decimal(price_info["final"]) / 100
        original_price = Decimal(price_info["initial"]) / 100
        currency = price_info["currency"]
        discount = price_info.get("discount_percent")

        return self._build_domain(
            app_id=app_id,
            name=data["name"],
            price=price,
            original_price=original_price,
            discount_percent=discount,
            currency=currency,
        )
