"""Worker for checking game prices."""
import logging

from app.core.db import SessionLocal
from app.integrations.parsers.steam.client import SteamClient
from app.integrations.parsers.steam.parser import SteamParser
from app.models.game import Game
from app.repositories.price_repository import PriceRepository
from app.services.price_monitor_service import PriceMonitorService

logger = logging.getLogger(__name__)


def check_prices() -> None:
    """Check prices for all games in watchlists."""
    session = SessionLocal()

    try:
        games = session.query(Game).filter(Game.watchlist_items.any()).all()
        logger.info(f"Checking prices for {len(games)} games in watchlists")

        client = SteamClient()
        parser = SteamParser(client)
        game_repo = PriceRepository(session)
        monitor = PriceMonitorService(session, game_repo, parser)

        for game in games:
            monitor.check_game(game)

    except Exception:
        logger.exception("Error in price check")
    finally:
        session.close()
