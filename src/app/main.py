import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

from app.api.exception_handlers import (
    business_error_handler,
    unhandled_exception_handler,
)
from app.api.v1 import api_router
from app.core.db import init_db
from app.core.exceptions.base import BusinessError
from app.core.logging import setup_logging
from app.workers.scheduler import start_scheduler

setup_logging()
logger = logging.getLogger(__name__)

# Rate limiter
limiter = Limiter(key_func=get_remote_address)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    logger.info("Application startup")
    init_db()
    start_scheduler()
    yield
    logger.info("Application shutdown")


app = FastAPI(
    title="GamesPriceTracker API",
    description="Steam game price tracking system with automatic parsing",
    version="1.0.0",
    lifespan=lifespan,
)

# Rate limiting
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_exception_handler(BusinessError, business_error_handler)  # type: ignore[arg-type]
app.add_exception_handler(Exception, unhandled_exception_handler)

# API v1
app.include_router(api_router, prefix="/api/v1")


@app.get("/health")
async def health_check() -> dict[str, str | bool]:
    """Health check endpoint with basic status information."""
    from sqlalchemy import text

    from app.core.db import SessionLocal

    db_healthy = False
    try:
        # Check database connection
        session = SessionLocal()
        session.execute(text("SELECT 1"))
        session.close()
        db_healthy = True
    except Exception:
        pass

    return {
        "status": "ok" if db_healthy else "degraded",
        "database": db_healthy,
    }
