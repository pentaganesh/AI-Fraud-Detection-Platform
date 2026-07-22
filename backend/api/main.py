from fastapi import FastAPI

from backend.api.handlers import register_exception_handlers
# NEW: Import centralized exception-handler registration.

from backend.api.middleware.request_logging import RequestLoggingMiddleware
from backend.api.routes import health, screening
from backend.core.config import get_settings

settings = get_settings()


app = FastAPI(
    title=settings.app_name,
    description=settings.app_description,
    version=settings.app_version,
    debug=settings.debug,
)


register_exception_handlers(app)
# NEW: Register application, validation, and unexpected exception handlers.


app.add_middleware(RequestLoggingMiddleware)


app.include_router(
    health.router,
    prefix="/api/v1",
    tags=["health"],
)
# UPDATED: Use "/api/v1" because the health router already defines "/health".


app.include_router(
    screening.router,
    prefix="/api/v1",
    tags=["fraud-screening"],
)


@app.get("/")
def root() -> dict[str, str]:
    return {
        "status": "running",
        "message": settings.app_name,
        "version": settings.app_version,
    }
    # UPDATED: Restore the "status" field required by the existing API tests.