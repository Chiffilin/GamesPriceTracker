# app/core/deps.py
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.core.db import get_session
from app.core.exceptions.user import UserNotAuthorized, UserNotFoundError
from app.core.jwt import decode_access_token
from app.models.user import User

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_session),
) -> User:
    payload = decode_access_token(token)

    sub = payload.get("sub")
    if sub is None:
        raise UserNotAuthorized()

    user_id = int(sub)

    user = db.get(User, user_id)
    if user is None:
        raise UserNotFoundError(user_id)

    return user
