from fastapi.testclient import TestClient

from backend.api.main import app


client = TestClient(app)


def test_application_exception_response() -> None:
    """
    Verify that AppException returns the standard error response.
    """
    request_id = "test-app-error-123"

    response = client.get(
        "/api/v1/health/test-error",
        headers={
            "X-Request-ID": request_id,
        },
    )

    assert response.status_code == 400
    assert response.headers["X-Request-ID"] == request_id

    assert response.json() == {
        "error": {
            "code": "TEST_ERROR",
            "message": "This is a controlled test error",
            "details": {
                "source": "health_route",
            },
        },
        "request_id": request_id,
    }


def test_validation_exception_response() -> None:
    """
    Verify that invalid request data returns the standard validation error.
    """
    request_id = "test-validation-error-123"

    response = client.post(
        "/api/v1/screen",
        headers={
            "X-Request-ID": request_id,
        },
        json={
            "transaction_id": "TXN-INVALID",
            "amount": -100,
            "country": "US",
            "is_international": False,
        },
    )

    response_data = response.json()

    assert response.status_code == 422
    assert response.headers["X-Request-ID"] == request_id
    assert response_data["error"]["code"] == "VALIDATION_ERROR"
    assert response_data["error"]["message"] == "Request validation failed"
    assert response_data["error"]["details"]
    assert response_data["request_id"] == request_id


def test_generated_request_id_is_returned_for_error() -> None:
    """
    Verify that the middleware creates a request ID when none is supplied.
    """
    response = client.get("/api/v1/health/test-error")

    response_data = response.json()

    assert response.status_code == 400
    assert "X-Request-ID" in response.headers
    assert response_data["request_id"] == response.headers["X-Request-ID"]


def test_unexpected_exception_response() -> None:
    """
    Verify that unexpected errors return a safe 500 response.
    """
    safe_client = TestClient(
        app,
        raise_server_exceptions=False,
    )
    # NEW: Prevent TestClient from re-raising the RuntimeError.

    request_id = "test-internal-error-123"

    response = safe_client.get(
        "/api/v1/health/test-unexpected-error",
        headers={
            "X-Request-ID": request_id,
        },
    )

    assert response.status_code == 500
    assert response.headers["X-Request-ID"] == request_id

    assert response.json() == {
        "error": {
            "code": "INTERNAL_SERVER_ERROR",
            "message": "An unexpected error occurred",
            "details": None,
        },
        "request_id": request_id,
    }

    assert "Sensitive internal information" not in response.text
    # NEW: Confirm private internal details are not exposed to clients.