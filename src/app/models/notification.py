import enum

from sqlalchemy import Column, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql.sqltypes import DateTime, Enum, Integer, String, Text

from app.models.base import Base


class NotificationStatus(str, enum.Enum):
    PENDING = "PENDING"
    SENT = "SENT"
    FAILED = "FAILED"


class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True)

    user_id = Column(Integer, ForeignKey("users.id"))
    game_id = Column(Integer, ForeignKey("games.id"))

    type = Column(String, nullable=False)
    message = Column(Text, nullable=False)

    status: NotificationStatus = Column(Enum(NotificationStatus), default=NotificationStatus.PENDING)  # type: ignore[assignment]

    retry_count = Column(Integer, default=0)

    sent_at = Column(DateTime, nullable=True)

    # Relationships
    user = relationship("User", foreign_keys=[user_id])
