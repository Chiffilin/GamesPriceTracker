from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.db import get_session
from app.repositories.price_repository import PriceRepository
from app.services.price_tracker import PriceTrackerService


def get_price_service(
    session: Session = Depends(get_session),
) -> PriceTrackerService:
    repository = PriceRepository(session)
    return PriceTrackerService(repository)
