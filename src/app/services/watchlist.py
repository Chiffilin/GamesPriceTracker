"""Service for managing user watchlist."""
import logging
from collections.abc import Sequence
from sqlite3 import IntegrityError

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.exceptions.watchlist import WatchlistItemAlreadyExists, WatchlistItemNotFound
from app.integrations.parsers.steam.client import SteamClient
from app.integrations.parsers.steam.parser import SteamParser
from app.models.game import Game
from app.models.user import User
from app.models.watchlist import Watchlist

logger = logging.getLogger(__name__)


class WatchlistService:
    """Service for working with watchlist."""

    def __init__(self, db: Session) -> None:
        self.db = db
        self.steam_client = SteamClient()
        self.steam_parser = SteamParser(self.steam_client)

    def add_game(self, user: User, steam_app_id: str) -> Watchlist:
        """Add game to watchlist by Steam App ID.

        If game not in DB - automatically parses from Steam.

        Args:
            user: User
            steam_app_id: Steam App ID of the game

        Returns:
            Created watchlist entry
        """
        # Search game by external_id (Steam App ID)
        game = self.db.scalar(select(Game).where(Game.external_id == steam_app_id))

        # If game not found - parse from Steam
        if not game:
            logger.info(f"Game {steam_app_id} not found, parsing from Steam")
            parsed = self.steam_parser.parse_single(steam_app_id)

            if not parsed:
                raise ValueError(f"Failed to parse game {steam_app_id} from Steam")

            game = Game(
                title=parsed.title,
                external_id=parsed.external_id,
                last_discount_percent=parsed.discount_percent or 0,
                last_price=float(parsed.price),
                currency=parsed.currency,
            )
            self.db.add(game)
            self.db.flush()  # Get ID without commit
            logger.info(f"Created game {game.id}: {game.title}")

            # Save first price to history
            from app.models.price import Price
            price_record = Price(
                game_id=game.id,
                store="steam",
                value=float(parsed.price),
            )
            self.db.add(price_record)
            logger.info(f"Initial price saved: {parsed.price}")

        # Check for duplicate
        exists = self.db.scalar(
            select(Watchlist).where(
                Watchlist.user_id == user.id,
                Watchlist.game_id == game.id,
            )
        )
        if exists:
            raise WatchlistItemAlreadyExists(game_id=game.id)

        item = Watchlist(user_id=user.id, game_id=game.id)

        try:
            self.db.add(item)
            self.db.commit()
        except IntegrityError as err:
            self.db.rollback()
            raise WatchlistItemNotFound(game_id=game.id) from err

        self.db.refresh(item)
        return item

    def get_all(self, user: User) -> Sequence[Watchlist]:
        """Get all games from user watchlist."""
        return self.db.scalars(select(Watchlist).where(Watchlist.user_id == user.id)).all()

    def remove(self, user: User, game_id: int) -> None:
        """Remove game from user watchlist."""
        item = self.db.scalar(
            select(Watchlist).where(
                Watchlist.user_id == user.id,
                Watchlist.game_id == game_id,
            )
        )
        if not item:
            raise WatchlistItemNotFound(game_id=game_id)

        self.db.delete(item)
        self.db.commit()
