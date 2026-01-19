import logging

from fastapi import Request, status
from fastapi.responses import JSONResponse

from app.core.exceptions import PriceNotFoundError, PriceServiceError

logger = logging.getLogger(__name__)


async def price_not_found_handler(request: Request, exc: Exception) -> JSONResponse:
    if isinstance(exc, PriceNotFoundError):
        return JSONResponse(status_code=404, content={"detail": str(exc)})

    return JSONResponse(status_code=500, content={"detail": "Internal server error"})


async def price_service_error_handler(request: Request, exc: Exception) -> JSONResponse:
    if isinstance(exc, PriceServiceError):
        return JSONResponse(status_code=400, content={"detail": str(exc)})

    return JSONResponse(status_code=500, content={"detail": "Internal server error"})


async def unhandled_exception_handler(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    logger.exception(
        "Unhandled error on %s %s",
        request.method,
        request.url.path,
    )

    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "Internal server error"},
    )
