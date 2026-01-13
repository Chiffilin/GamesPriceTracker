from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.models.price import Price
from app.repositories.price_repository import PriceRepository
from app.services.price_tracker import PriceTrackerService

router = APIRouter(prefix="/prices", tags=["prices"])


def get_price_service(
    db: Annotated[Session, Depends(get_db)],
) -> PriceTrackerService:
    repo = PriceRepository(db)
    return PriceTrackerService(repo)


@router.post("/")
def add_price(
    game: str,
    price: float,
    service: Annotated[PriceTrackerService, Depends(get_price_service)],
) -> dict[str, str]:
    service.add_price(game, price)
    return {"status": "ok"}


@router.get("/")
def get_prices(
    service: Annotated[PriceTrackerService, Depends(get_price_service)],
) -> list[Price]:
    return list(service.get_history())
