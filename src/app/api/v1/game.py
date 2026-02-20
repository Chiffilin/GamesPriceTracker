
from fastapi import APIRouter, Depends, HTTPException, Path, Query, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.db import get_session
from app.models.game import Game
from app.repositories.price_repository import PriceRepository
from app.schemas.game import GameRead
from app.schemas.pagination import PaginatedResponse
from app.schemas.price import PriceRead

router = APIRouter()


def _get_game_by_identifier(db: Session, identifier: str) -> Game:
    """Find game by ID (internal or external_id).

    First try as number (internal ID), then as external_id.
    """
    # Try as internal ID
    if identifier.isdigit():
        game = db.get(Game, int(identifier))
        if game:
            return game

    # Search by external_id
    game = db.scalar(select(Game).where(Game.external_id == identifier))
    if not game:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Game with ID '{identifier}' not found"
        )
    return game


@router.get("", response_model=PaginatedResponse[GameRead], status_code=status.HTTP_200_OK)
def get_all_games(
    offset: int = Query(0, ge=0, description="Offset"),
    limit: int = Query(default=50, ge=1, le=100, description="Limit"),
    db: Session = Depends(get_session),
) -> PaginatedResponse[GameRead]:
    """Get list of all games with pagination."""
    stmt = select(Game).offset(offset).limit(limit)
    games = db.scalars(stmt).all()

    total_stmt = select(Game)
    total = len(db.scalars(total_stmt).all())

    return PaginatedResponse(
        items=[GameRead.model_validate(g) for g in games],
        total=total,
        offset=offset,
        limit=limit,
    )


@router.get("/{game_id}", response_model=GameRead, status_code=status.HTTP_200_OK)
def get_game(
    game_id: str = Path(..., description="Game ID (internal or Steam App ID)"),
    db: Session = Depends(get_session),
) -> Game:
    """Get game by ID.

    Accepts:
    - Internal ID: 1, 2, 3
    - Steam App ID: 730, 570, 1091500
    """
    return _get_game_by_identifier(db, game_id)


@router.get("/{game_id}/prices", response_model=list[PriceRead], status_code=status.HTTP_200_OK)
def get_game_price_history(
    game_id: str = Path(..., description="Game ID (internal or Steam App ID)"),
    limit: int = Query(default=50, ge=1, le=100, description="Limit"),
    db: Session = Depends(get_session),
) -> list[PriceRead]:
    """Get game price history.

    Accepts:
    - Internal ID: 1, 2, 3
    - Steam App ID: 730, 570, 1091500
    """
    game = _get_game_by_identifier(db, game_id)

    repo = PriceRepository(db)
    prices = repo.get_all(game_id=game.id, limit=limit)

    return [PriceRead.model_validate(p) for p in prices]
