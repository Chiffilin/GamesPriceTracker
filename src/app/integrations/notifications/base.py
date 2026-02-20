from abc import ABC, abstractmethod

from app.models.notification import Notification


class NotificationChannel(ABC):
    @abstractmethod
    def send(self, notification: Notification) -> None:
        pass
