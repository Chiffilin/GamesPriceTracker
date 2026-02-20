import logging
from datetime import UTC, datetime

from app.integrations.notifications.base import NotificationChannel
from app.models.notification import Notification, NotificationStatus
from app.repositories.notification_repository import NotificationRepository

logger = logging.getLogger(__name__)


class NotificationDispatcher:
    MAX_RETRIES = 3

    def __init__(self, repo: NotificationRepository, channel: NotificationChannel) -> None:
        self.repo = repo
        self.channel = channel

    def dispatch(self) -> None:
        notifications = self.repo.get_pending()
        logger.info(f"Found {len(notifications)} pending notifications")

        for notification in notifications:
            self._process_notification(notification)

        self.repo.commit()

    def _process_notification(self, notification: Notification) -> None:
        try:
            logger.info(f"Processing notification {notification.id}")
            self.channel.send(notification)

            notification.status = NotificationStatus.SENT
            notification.sent_at = datetime.now(UTC)  # type: ignore[assignment]

        except Exception:
            logger.exception(f"Failed to send notification {notification.id}")
            notification.retry_count += 1  # type: ignore[assignment]

            if notification.retry_count >= self.MAX_RETRIES:
                notification.status = NotificationStatus.FAILED
