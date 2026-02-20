from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.core.exceptions.game import GameAlreadyExistsError, GameNotFoundError
from app.models.game import Game
from app.schemas.game import GameRead


class GameService:
    def __init__(self, db: Session):
        self.db = db

    def create_game(self, data: GameRead) -> Game:
        existing = self.db.get(Game, data.id)
        if existing:
            raise GameAlreadyExistsError(data.id)

        game = Game(
            id=data.id,
            title=data.title,
            external_id=data.external_id,
            last_discount_percent=data.last_discount_percent,
            last_price=data.last_price,
            currency=data.currency,
        )

        self.db.add(game)
        self.db.commit()
        self.db.refresh(game)

        return game

    def delete_game(self, game_id: int) -> Game:
        game = self.db.get(Game, game_id)

        if game is None:
            raise GameNotFoundError(game_id=game_id)

        self.db.delete(game)
        self.db.commit()

        return game

    def get_all(self) -> Sequence[Game]:
        stmt = select(Game).options(selectinload(Game.prices))
        return self.db.execute(stmt).scalars().all()

    def get_by_id(self, game_id: int) -> Game:
        stmt = select(Game).where(Game.id == game_id).options(selectinload(Game.prices))

        game = self.db.execute(stmt).scalar_one_or_none()

        if game is None:
            raise GameNotFoundError(game_id=game_id)

        return game
