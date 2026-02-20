import logging

from fastapi import APIRouter, Depends, Query, status

from app.api.dependencies import get_price_service
from app.schemas.pagination import PaginatedResponse
from app.schemas.price import PriceRead
from app.services.price_tracker import PriceTrackerService

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/", response_model=PaginatedResponse[PriceRead], status_code=status.HTTP_200_OK)
def get_price_history(
    game_id: int | None = Query(default=None, description="Filter by game ID"),
    store: str | None = Query(default=None, description="Filter by store"),
    offset: int = Query(0, ge=0, description="Pagination offset"),
    limit: int = Query(default=10, ge=1, le=100, description="Number of records"),
    service: PriceTrackerService = Depends(get_price_service),
) -> PaginatedResponse[PriceRead]:
    """Get price history with filters.

    Args:
        game_id: Filter by game ID
        store: Filter by store
        offset: Pagination offset
        limit: Number of records

    Returns:
        List of prices with pagination
    """
    items, total = service.get_history(
        game_id=game_id,
        store=store,
        value=None,
        offset=offset,
        limit=limit,
    )

    return PaginatedResponse(
        items=[PriceRead.model_validate(p) for p in items],
        total=total,
        offset=offset,
        limit=limit,
    )
