from typing import Any

from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from backend.api.exceptions import AppException
from backend.core.logging import get_logger

logger = get_logger(__name__)


def get_request_id(request: Request) -> str | None:
    """
    Return the request ID stored by the request logging middleware.
    """
    return getattr(request.state, "request_id", None)


def build_error_response(
    *,
    code: str,
    message: str,
    request_id: str | None,
    details: Any | None = None,
) -> dict[str, Any]:
    """
    Create the standard API error response.
    """
    return {
        "error": {
            "code": code,
            "message": message,
            "details": details,
        },
        "request_id": request_id,
    }


async def app_exception_handler(
    request: Request,
    exc: AppException,
) -> JSONResponse:
    """
    Handle expected application errors.
    """
    request_id = get_request_id(request)

    logger.warning(
        "application_error",
        extra={
            "request_id": request_id,
            "error_code": exc.code,
            "status_code": exc.status_code,
            "path": request.url.path,
        },
    )

    content = build_error_response(
        code=exc.code,
        message=exc.message,
        details=exc.details,
        request_id=request_id,
    )

    return JSONResponse(
        status_code=exc.status_code,
        content=jsonable_encoder(content),
        headers={"X-Request-ID": request_id} if request_id else None,
    )


async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError,
) -> JSONResponse:
    """
    Handle request validation errors.
    """
    request_id = get_request_id(request)

    logger.warning(
        "request_validation_failed",
        extra={
            "request_id": request_id,
            "path": request.url.path,
            "validation_errors": exc.errors(),
        },
    )

    content = build_error_response(
        code="VALIDATION_ERROR",
        message="Request validation failed",
        details=exc.errors(),
        request_id=request_id,
    )

    return JSONResponse(
        status_code=422,
        content=jsonable_encoder(content),
        headers={"X-Request-ID": request_id} if request_id else None,
    )


async def unexpected_exception_handler(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    """
    Handle unexpected internal errors.
    """
    request_id = get_request_id(request)

    logger.exception(
        "unexpected_application_error",
        extra={
            "request_id": request_id,
            "path": request.url.path,
            "exception_type": type(exc).__name__,
        },
    )

    content = build_error_response(
        code="INTERNAL_SERVER_ERROR",
        message="An unexpected error occurred",
        details=None,
        request_id=request_id,
    )

    return JSONResponse(
        status_code=500,
        content=jsonable_encoder(content),
        headers={"X-Request-ID": request_id} if request_id else None,
    )


def register_exception_handlers(app: FastAPI) -> None:
    """
    Register all centralized exception handlers.
    """
    app.add_exception_handler(
        AppException,
        app_exception_handler,
    )

    app.add_exception_handler(
        RequestValidationError,
        validation_exception_handler,
    )

    app.add_exception_handler(
        Exception,
        unexpected_exception_handler,
    )