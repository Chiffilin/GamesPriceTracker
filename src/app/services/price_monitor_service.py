import logging
from typing import Any

from sqlalchemy.orm import Session

from app.models.game import Game
from app.models.notification import Notification, NotificationStatus
from app.models.price import Price
from app.repositories.price_repository import PriceRepository

logger = logging.getLogger(__name__)


class PriceMonitorService:
    def __init__(self, session: Session, game_repo: PriceRepository, steam_parser: Any) -> None:
        self.session = session
        self.game_repo = game_repo
        self.steam_parser = steam_parser

    def check_game(self, game: Game) -> None:
        try:
            parsed = self.steam_parser.parse_single(game.external_id)

            if not parsed:
                logger.warning(f"Steam parsing failed for game {game.id}")
                return

            old_discount = game.last_discount_percent or 0
            new_discount = parsed.discount_percent or 0
            old_price = game.last_price
            new_price = float(parsed.price)

            logger.info(
                f"[Game {game.id}] Old: {old_price} ({old_discount}%), "
                f"New: {new_price} ({new_discount}%)"
            )

            # Save price history ONLY if price changed
            if old_price != new_price:
                price_record = Price(
                    game_id=game.id,
                    store="steam",
                    value=new_price,
                )
                self.session.add(price_record)
                logger.info(f"Price history saved for game {game.id}: {new_price}")

            # Notifications on discount increase
            if new_discount > old_discount:
                for watch in game.watchlist_items:
                    existing = (
                        self.session.query(Notification)
                        .filter(
                            Notification.user_id == watch.user_id,
                            Notification.game_id == game.id,
                            Notification.type == "PRICE_DROP",
                            Notification.status == NotificationStatus.PENDING,  # type: ignore[arg-type]
                        )
                        .first()
                    )

                    if existing:
                        logger.info(
                            f"Duplicate notification skipped (user={watch.user_id}, game={game.id})"
                        )
                        continue

                    notification = Notification(
                        user_id=watch.user_id,
                        game_id=game.id,
                        type="PRICE_DROP",
                        message=(
                            f"{game.title} now has "
                            f"{new_discount}% discount! "
                            f"New price: {parsed.price} {parsed.currency}"
                        ),
                        status=NotificationStatus.PENDING,
                    )

                    self.session.add(notification)

                logger.info(
                    f"Notifications created for game {game.id} (discount increased to {new_discount}%)"
                )

            # Update cache in games table
            game.last_discount_percent = new_discount
            game.last_price = new_price
            game.currency = parsed.currency

            self.session.commit()
        except Exception:
            logger.exception(f"Error checking game {game.id}")
            self.session.rollback()
