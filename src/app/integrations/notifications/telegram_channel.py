from app.integrations.notifications.base import NotificationChannel
from app.models.notification import Notification


class TelegramChannel(NotificationChannel):
    def send(self, notification: Notification) -> None:
        print(f"[TELEGRAM] {notification.message}")
