from collections.abc import Sequence

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.db import get_session
from app.models.game import Game
from app.schemas.game import GameRead
from app.services.game import GameService

router = APIRouter(prefix="/games", tags=["Games"])


@router.post("", response_model=GameRead, status_code=status.HTTP_201_CREATED)
def add_to_watchlist(
    data: GameRead,
    db: Session = Depends(get_session),
) -> Game:
    service = GameService(db)
    return service.create_game(data)


@router.delete("/{game_id}", response_model=GameRead, status_code=status.HTTP_200_OK)
def delete_price(
    game_id: int,
    db: Session = Depends(get_session),
) -> Game:
    service = GameService(db)
    return service.delete_game(game_id)


@router.get("", response_model=list[GameRead], status_code=status.HTTP_200_OK)
def get_all_games(db: Session = Depends(get_session)) -> Sequence[Game]:
    service = GameService(db)
    return service.get_all()


@router.get("/{game_id}", response_model=GameRead, status_code=status.HTTP_200_OK)
def get_game(
    game_id: int,
    db: Session = Depends(get_session),
) -> Game:
    service = GameService(db)
    game = service.get_by_id(game_id)

    return game
