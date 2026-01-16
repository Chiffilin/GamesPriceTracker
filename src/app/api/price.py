from collections.abc import Sequence

from fastapi import APIRouter, Depends

from app.api.dependencies import get_price_service
from app.models.price import Price
from app.schemas.price import PriceCreate, PriceRead
from app.services.price_tracker import PriceTrackerService

router = APIRouter(prefix="/prices", tags=["prices"])


@router.post("/",response_model = PriceCreate)
def add_price(
    data: PriceCreate,
    service: PriceTrackerService = Depends(get_price_service)
) -> Price:
    return service.add_price(data)


@router.get("/", response_model=list[PriceRead])
def get_prices(
    service: PriceTrackerService = Depends(get_price_service)
) -> Sequence[Price]:
    return service.get_history()
