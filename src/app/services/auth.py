from sqlalchemy.orm import Session

from app.core.exceptions.auth import InvalidCredentialsError, UserAlreadyExistsError
from app.core.jwt import create_access_token
from app.core.security import hash_password, verify_password
from app.models.user import User
from app.schemas.user import UserCreate


class AuthService:
    def __init__(self, db: Session):
        self.db = db

    def register(self, data: UserCreate) -> User:
        existing = self.db.query(User).filter(User.email == data.email).first()
        if existing:
            raise UserAlreadyExistsError()

        user = User(
            username=data.username,
            email=data.email,
            hashed_password=hash_password(data.password),
        )

        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def login(self, email: str, password: str) -> str:
        user = self.db.query(User).filter(User.email == email).first()

        if not user:
            raise InvalidCredentialsError()

        if not verify_password(password, user.hashed_password):
            raise InvalidCredentialsError()

        return create_access_token(user.id)
