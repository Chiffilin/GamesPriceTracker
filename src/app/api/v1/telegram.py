from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.db import get_session
from app.core.deps import get_current_user
from app.models.user import User

router = APIRouter()


@router.post("/telegram/bind", status_code=status.HTTP_200_OK)
def bind_telegram(
    chat_id: str,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_session),
) -> dict[str, str]:
    """Bind Telegram chat ID to user account."""
    user.telegram_chat_id = chat_id
    db.commit()
    return {"message": "Telegram chat ID bound successfully"}


@router.delete("/telegram/unbind", status_code=status.HTTP_200_OK)
def unbind_telegram(
    user: User = Depends(get_current_user),
    db: Session = Depends(get_session),
) -> dict[str, str]:
    """Unbind Telegram chat ID from user account."""
    user.telegram_chat_id = None
    db.commit()
    return {"message": "Telegram chat ID unbound successfully"}
