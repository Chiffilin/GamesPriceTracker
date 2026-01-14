
from fastapi import APIRouter
from sqlalchemy.orm import Session

from app.repositories.price_repository import PriceRepository
from app.services.price_tracker import PriceTrackerService

router = APIRouter(prefix="/prices", tags=["prices"])


def get_service(
    session: Session
) -> PriceTrackerService:
    repository = PriceRepository(session)
    return PriceTrackerService(repository)


@router.post("/")
async def add_price(
    game: str,
    price: float,
    service: PriceTrackerService
) -> dict[str, str]:
    service.add_price(game, price)
    return {"status": "ok"}


@router.get("/")
async def get_prices(
    service: PriceTrackerService
) -> list[dict[str, str | float]]:
    history = service.get_history()
    return [
        {
            "game": p.game,
            "price": p.price,
            "timestamp": p.created_at.isoformat(),
        }
        for p in history
    ]
