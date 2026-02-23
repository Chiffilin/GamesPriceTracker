import logging

from telegram import Bot
from telegram.error import TelegramError

from app.core.config import settings
from app.integrations.notifications.base import NotificationChannel
from app.models.notification import Notification

logger = logging.getLogger(__name__)


class TelegramChannel(NotificationChannel):
    def __init__(self) -> None:
        self.bot: Bot | None = None
        if settings.telegram_bot_token:
            self.bot = Bot(token=settings.telegram_bot_token)

    def send(self, notification: Notification) -> None:
        if not self.bot or not settings.telegram_chat_id:
            logger.warning("Telegram not configured, skipping notification")
            return

        try:
            # Get user's telegram chat_id from notification or use default
            chat_id = settings.telegram_chat_id

            message = self._format_message(notification)
            self.bot.send_message(chat_id=chat_id, text=message, parse_mode="HTML")
            logger.info(f"Telegram notification sent: {notification.id}")
        except TelegramError as e:
            logger.error(f"Failed to send Telegram notification: {e}")
            raise

    def _format_message(self, notification: Notification) -> str:
        """Format notification message for Telegram."""
        return f"🎮 <b>Price Alert!</b>\n\n{notification.message}"
