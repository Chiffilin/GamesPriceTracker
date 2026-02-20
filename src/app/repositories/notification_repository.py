from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.notification import Notification, NotificationStatus


class NotificationRepository:
    def __init__(self, session: Session):
        self.session = session

    def create(self, notification: Notification) -> None:
        self.session.add(notification)
        self.session.commit()

    def get_pending(self) -> list[Notification]:
        result = self.session.execute(
            select(Notification).where(Notification.status == NotificationStatus.PENDING)  # type: ignore[arg-type]
        )
        return list(result.scalars().all())

    def save(self, notification: Notification) -> None:
        self.session.add(notification)
        self.session.commit()

    def commit(self) -> None:
        self.session.commit()
