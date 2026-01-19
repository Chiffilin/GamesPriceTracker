import logging

from fastapi import FastAPI

from app.api import price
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
app = FastAPI(title="GamesPriceTracker")
app.add_exception_handler(PriceNotFoundError, price_not_found_handler)
app.add_exception_handler(PriceServiceError, price_service_error_handler)
app.add_exception_handler(Exception, unhandled_exception_handler)


@app.on_event("startup")
def on_startup() -> None:
    logger.info("Application started")
    init_db()


app.include_router(price.router)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
