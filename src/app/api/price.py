import logging

from fastapi import APIRouter, Depends, Query, status

from app.api.dependencies import get_price_service
from app.models.price import Price
from app.schemas.pagination import PaginatedResponse
from app.schemas.price import PriceCreate, PriceRead, PriceUpdate
from app.services.price_tracker import PriceTrackerService

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/prices", tags=["Prices"])


@router.post("/", response_model=PriceRead, status_code=status.HTTP_201_CREATED)
def add_price(
    data: PriceCreate,
    service: PriceTrackerService = Depends(get_price_service),
) -> Price:
    """
    Create a new price record.

    Args:
        data: Price data from request body.
        service: Injected price service.

    Returns:
        Created price.
    """
    logger.info("POST /prices")
    return service.add_price(data)


@router.get("/", response_model=PaginatedResponse[PriceRead], status_code=status.HTTP_200_OK)
def get_price_history(
    game_id: int | None = Query(default=None),
    store: str | None = Query(default=None),
    value: float | None = Query(default=None),
    offset: int = Query(0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    service: PriceTrackerService = Depends(get_price_service),
) -> PaginatedResponse[PriceRead]:
    """
    Get price history.

    Args:
        game_id: Price data from request body.
        store: Price data from request body.
        value: Price data from request body.
        offset: Price data from request body.
        limit: Price data from request body.
        service: Injected price service.

    Returns:
        List of price history.
    """
    items, total = service.get_history(
        game_id=game_id,
        store=store,
        value=value,
        offset=offset,
        limit=limit,
    )

    return PaginatedResponse(
        items=[PriceRead.model_validate(p) for p in items],
        total=total,
        offset=offset,
        limit=limit,
    )


@router.patch("/{price_id}", response_model=PriceRead, status_code=status.HTTP_200_OK)
def update_price(
    price_id: int,
    data: PriceUpdate,
    service: PriceTrackerService = Depends(get_price_service),
) -> Price:
    """
    Update a price record.

    Args:
        price_id: Price data from request body.
        data: Price data from request body.
        service: Injected price service.

    Returns:
        Updated price.
    """
    return service.update_price(price_id, data)


@router.delete("/{price_id}", response_model=PriceRead, status_code=status.HTTP_200_OK)
def delete_price(
    price_id: int,
    service: PriceTrackerService = Depends(get_price_service),
) -> Price:
    return service.delete_price(price_id)
