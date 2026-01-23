from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.db import get_session
from app.schemas.watchlist import WatchlistCreate, WatchlistRead
from app.services.watchlist import WatchlistService

router = APIRouter(prefix="/watchlist", tags=["Watchlist"])


@router.post("/", response_model=WatchlistRead)
def add_game(
    data: WatchlistCreate,
    db: Session = Depends(get_session),
) -> WatchlistRead:
    service = WatchlistService(db)
    game_data = service.add_game(
        user_id=1,
        game=data.game,
    )
    return WatchlistRead.model_validate(game_data)


@router.get("/", response_model=list[WatchlistRead])
def get_my_watchlist(
    db: Session = Depends(get_session),
) -> list[WatchlistRead]:
    service = WatchlistService(db)
    game_list = service.get_user_watchlist(user_id=1)
    return list(map(WatchlistRead.model_validate, game_list))
