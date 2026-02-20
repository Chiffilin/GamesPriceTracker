"""Unit tests for PriceMonitorService."""
from unittest.mock import Mock

from app.models.game import Game
from app.models.notification import Notification, NotificationStatus
from app.models.watchlist import Watchlist
from app.services.price_monitor_service import PriceMonitorService


class FakeParsedGame:
    """Mock parsed game data from Steam."""

    def __init__(self, price: float, currency: str, discount_percent: int) -> None:
        self.price = price
        self.currency = currency
        self.discount_percent = discount_percent


def test_creates_notification_when_discount_increases(db_session):
    """Should create notification when discount increases."""
    game = Game(
        title="Test Game",
        external_id="123",
        last_discount_percent=0,
        last_price=20,
        currency="USD",
    )
    db_session.add(game)
    db_session.commit()

    watch = Watchlist(user_id=1, game_id=game.id)
    db_session.add(watch)
    db_session.commit()

    mock_parser = Mock()
    mock_parser.parse_single.return_value = FakeParsedGame(
        price=10,
        currency="USD",
        discount_percent=50,
    )

    service = PriceMonitorService(
        session=db_session,
        game_repo=None,  # type: ignore
        steam_parser=mock_parser,
    )

    service.check_game(game)

    notifications = db_session.query(Notification).all()

    assert len(notifications) == 1
    assert notifications[0].status == NotificationStatus.PENDING
    assert notifications[0].game_id == game.id


def test_does_not_create_duplicate_notification(db_session):
    """Should not create duplicate notification if one already exists."""
    game = Game(
        title="Test Game",
        external_id="123",
        last_discount_percent=0,
    )
    db_session.add(game)
    db_session.commit()

    watch = Watchlist(user_id=1, game_id=game.id)
    db_session.add(watch)
    db_session.commit()

    existing = Notification(
        user_id=1,
        game_id=game.id,
        type="PRICE_DROP",
        message="Old notification",
        status=NotificationStatus.PENDING,
    )
    db_session.add(existing)
    db_session.commit()

    mock_parser = Mock()
    mock_parser.parse_single.return_value = FakeParsedGame(
        price=10,
        currency="USD",
        discount_percent=50,
    )

    service = PriceMonitorService(
        session=db_session,
        game_repo=None,  # type: ignore
        steam_parser=mock_parser,
    )

    service.check_game(game)

    notifications = db_session.query(Notification).all()

    assert len(notifications) == 1
