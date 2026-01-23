from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.db import get_session
from app.models.watchlist import Watchlist
from app.schemas.watchlist import WatchlistCreate, WatchlistRead
from app.services.watchlist import WatchlistService

router = APIRouter(prefix="/watchlist", tags=["Watchlist"])


@router.post("/", response_model=WatchlistRead)
def add_game(
    data: WatchlistCreate,
    db: Session = Depends(get_session),
) -> Watchlist:
    service = WatchlistService(db)
    return service.add_game(user_id=1, game=data.game)  # временно user_id=1


@router.get("/", response_model=list[WatchlistRead])
def get_my_watchlist(
    db: Session = Depends(get_session),
) -> list[Watchlist]:
    service = WatchlistService(db)
    return service.get_user_watchlist(user_id=1)
