import time
from collections.abc import Awaitable, Callable
from uuid import uuid4

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response

from backend.api.handlers import unexpected_exception_handler
# NEW: Import the centralized unexpected-exception handler.

from backend.core.logging import get_logger

logger = get_logger(__name__)


class RequestLoggingMiddleware(BaseHTTPMiddleware):
    """
    Log information about every incoming API request.

    The middleware also creates or preserves a request ID so that logs,
    responses, and exceptions can be traced together.
    """

    async def dispatch(
        self,
        request: Request,
        call_next: Callable[[Request], Awaitable[Response]],
    ) -> Response:
        """
        Process an incoming request and record execution information.
        """
        request_id = request.headers.get("X-Request-ID") or str(uuid4())

        request.state.request_id = request_id
        # NEW: Make the request ID available to routes and exception handlers.

        start_time = time.perf_counter()

        logger.info(
            "request_started",
            extra={
                "request_id": request_id,
                "method": request.method,
                "path": request.url.path,
            },
        )

        try:
            response = await call_next(request)

        except Exception as exc:
            duration_ms = round(
                (time.perf_counter() - start_time) * 1000,
                2,
            )

            logger.error(
                "request_failed",
                extra={
                    "request_id": request_id,
                    "method": request.method,
                    "path": request.url.path,
                    "duration_ms": duration_ms,
                    "exception_type": type(exc).__name__,
                },
            )

            response = await unexpected_exception_handler(
                request,
                exc,
            )
            # UPDATED: Return the standardized 500 response instead of re-raising.

        response.headers["X-Request-ID"] = request_id
        # UPDATED: Add the request ID to both successful and error responses.

        duration_ms = round(
            (time.perf_counter() - start_time) * 1000,
            2,
        )

        logger.info(
            "request_completed",
            extra={
                "request_id": request_id,
                "method": request.method,
                "path": request.url.path,
                "status_code": response.status_code,
                "duration_ms": duration_ms,
            },
        )

        return response