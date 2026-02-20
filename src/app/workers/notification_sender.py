"""Worker for sending notifications."""
import logging

from app.core.db import SessionLocal
from app.integrations.notifications.telegram_channel import TelegramChannel
from app.repositories.notification_repository import NotificationRepository
from app.services.notification_dispatcher import NotificationDispatcher

logger = logging.getLogger(__name__)


def send_notifications() -> None:
    """Send pending notifications."""
    session = SessionLocal()

    try:
        repo = NotificationRepository(session)
        channel = TelegramChannel()
        dispatcher = NotificationDispatcher(repo, channel)
        dispatcher.dispatch()
    except Exception:
        logger.exception("Error in notification dispatcher")
    finally:
        session.close()
