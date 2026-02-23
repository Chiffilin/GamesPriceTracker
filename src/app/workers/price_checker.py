"""Worker for checking game prices."""
import logging

from app.core.db import SessionLocal
from app.integrations.notifications.telegram_channel import TelegramChannel
from app.integrations.parsers.steam.client import SteamClient
from app.integrations.parsers.steam.parser import SteamParser
from app.models.game import Game
from app.repositories.notification_repository import NotificationRepository
from app.repositories.price_repository import PriceRepository
from app.services.notification_dispatcher import NotificationDispatcher
from app.services.price_monitor_service import PriceMonitorService

logger = logging.getLogger(__name__)


def check_prices() -> None:
    """Check prices for all games in watchlists and send notifications."""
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

        # Send notifications after price check
        logger.info("Sending notifications after price check")
        repo = NotificationRepository(session)
        channel = TelegramChannel()
        dispatcher = NotificationDispatcher(repo, channel)
        dispatcher.dispatch()

    except Exception:
        logger.exception("Error in price check")
    finally:
        session.close()
