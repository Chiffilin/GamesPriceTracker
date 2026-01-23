import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api import price, watchlist
from app.api.exception_handlers import (
    price_not_found_handler,
    price_service_error_handler,
    unhandled_exception_handler,
)
from app.core.db import init_db
from app.core.exceptions import PriceNotFoundError, PriceServiceError
from app.core.logging import setup_logging

setup_logging()
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    logger.info("Application startup")
    init_db()
    yield
    logger.info("Application shutdown")


app = FastAPI(
    title="GamesPriceTracker",
    lifespan=lifespan,
)
app.add_exception_handler(PriceNotFoundError, price_not_found_handler)
app.add_exception_handler(PriceServiceError, price_service_error_handler)
app.add_exception_handler(Exception, unhandled_exception_handler)


app.include_router(price.router)
app.include_router(watchlist.router)


@app.get("/health")
async def health_check() -> dict[str, str]:
    return {"status": "ok"}
