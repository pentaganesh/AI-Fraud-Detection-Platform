from fastapi import APIRouter

from backend.api.exceptions import AppException
# NEW: Import the custom application exception for centralized handler testing.


router = APIRouter(
    prefix="/health",
    tags=["Health"],
)


@router.get("")
def health_check() -> dict[str, str]:
    """
    Return basic health and service information.
    """
    return {
        "status": "healthy",
        "service": "fraud-detection-api",
        "version": "0.1.0",
    }


@router.get("/test-error")
def test_application_error() -> None:
    """
    Raise a controlled application error for exception-handler testing.
    """
    raise AppException(
        status_code=400,
        code="TEST_ERROR",
        message="This is a controlled test error",
        details={
            "source": "health_route",
        },
    )


@router.get("/test-unexpected-error")
def test_unexpected_error() -> None:
    """
    Raise an unexpected internal error for 500-handler testing.
    """
    raise RuntimeError("Sensitive internal information")
    # NEW: Temporary route used to verify the unexpected-error handler.