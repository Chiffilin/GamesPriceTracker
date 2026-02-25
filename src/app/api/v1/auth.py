from fastapi import APIRouter, Depends, Request, status
from fastapi.security import OAuth2PasswordRequestForm
from slowapi import Limiter
from slowapi.util import get_remote_address
from sqlalchemy.orm import Session

from app.core.db import get_session
from app.schemas.auth import TokenResponse
from app.schemas.user import UserCreate
from app.services.auth import AuthService

router = APIRouter()
limiter = Limiter(key_func=get_remote_address)


@router.post("/register", status_code=status.HTTP_201_CREATED)
@limiter.limit("5/hour")  # type: ignore[untyped-decorator]
def register(
    request: Request,
    data: UserCreate,
    db: Session = Depends(get_session),
) -> dict[str, str]:
    service = AuthService(db)
    service.register(data)

    return {"message": "User created"}


@router.post("/login", response_model=TokenResponse, status_code=status.HTTP_200_OK)
@limiter.limit("10/minute")  # type: ignore[untyped-decorator]
def login(
    request: Request,
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_session),
) -> TokenResponse:
    service = AuthService(db)
    token = service.login(
        email=form_data.username,  # username = email
        password=form_data.password,
    )

    return TokenResponse(access_token=token)
