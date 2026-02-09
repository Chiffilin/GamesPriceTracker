from collections.abc import Sequence

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.db import get_session
from app.core.deps import get_current_user
from app.models.user import User
from app.models.watchlist import Watchlist
from app.schemas.watchlist import WatchlistAdd, WatchlistRead
from app.services.watchlist import WatchlistService

router = APIRouter(prefix="/watchlist", tags=["Watchlist"])


@router.post("", response_model=WatchlistRead, status_code=status.HTTP_201_CREATED)
def add_to_watchlist(
    data: WatchlistAdd,
    db: Session = Depends(get_session),
    user: User = Depends(get_current_user),
) -> Watchlist:
    service = WatchlistService(db)
    return service.add_game(user, data.game_id)


@router.get("", response_model=Sequence[WatchlistRead], status_code=status.HTTP_200_OK)
def get_watchlist(
    db: Session = Depends(get_session),
    user: User = Depends(get_current_user),
) -> Sequence[Watchlist]:
    service = WatchlistService(db)
    return service.get_all(user)


@router.delete("/{game_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_from_watchlist(
    game_id: int,
    db: Session = Depends(get_session),
    user: User = Depends(get_current_user),
) -> None:
    service = WatchlistService(db)
    service.remove(user, game_id)
