import logging

from fastapi import Request
from fastapi.responses import JSONResponse

from app.core.exceptions.base import BusinessError

logger = logging.getLogger(__name__)


async def business_error_handler(
    request: Request,
    exc: BusinessError,
) -> JSONResponse:
    if isinstance(exc, BusinessError):
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "detail": exc.detail,
                "error_code": exc.error_code,
            },
        )

    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error", "error_code": "INTERNAL_ERROR"},
    )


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
        status_code=500,
        content={
            "detail": "Internal server error",
            "error_code": "INTERNAL_ERROR",
        },
    )
