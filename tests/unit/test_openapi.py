from fastapi.testclient import TestClient

from backend.api.main import app


client = TestClient(app)


def test_openapi_metadata() -> None:
    """
    Verify that the OpenAPI specification contains
    the correct application metadata.
    """
    response = client.get("/openapi.json")

    assert response.status_code == 200

    openapi_schema = response.json()
    application_info = openapi_schema["info"]

    assert application_info["title"] == "AI Fraud Detection Platform"
    assert application_info["version"] == "0.1.0"


def test_openapi_contains_health_endpoint() -> None:
    """
    Verify that the health endpoint appears in OpenAPI documentation.
    """
    response = client.get("/openapi.json")

    assert response.status_code == 200

    openapi_schema = response.json()
    documented_paths = openapi_schema["paths"]

    assert "/api/v1/health" in documented_paths
    assert "get" in documented_paths["/api/v1/health"]


def test_openapi_contains_screening_endpoint() -> None:
    """
    Verify that the fraud-screening endpoint appears
    in OpenAPI documentation.
    """
    response = client.get("/openapi.json")

    assert response.status_code == 200

    openapi_schema = response.json()
    documented_paths = openapi_schema["paths"]

    assert "/api/v1/screen" in documented_paths
    assert "post" in documented_paths["/api/v1/screen"]


def test_openapi_contains_request_and_response_schemas() -> None:
    """
    Verify that the real transaction request and fraud response models
    appear in the OpenAPI component schemas.
    """
    response = client.get("/openapi.json")

    assert response.status_code == 200

    openapi_schema = response.json()
    component_schemas = openapi_schema["components"]["schemas"]

    assert "TransactionRequest" in component_schemas
    # UPDATED: Match the actual request model in transaction.py.

    assert "FraudScreeningResponse" in component_schemas


def test_swagger_documentation_is_available() -> None:
    """
    Verify that FastAPI Swagger UI is available.
    """
    response = client.get("/docs")

    assert response.status_code == 200
    assert "swagger" in response.text.lower()


def test_redoc_documentation_is_available() -> None:
    """
    Verify that FastAPI ReDoc documentation is available.
    """
    response = client.get("/redoc")

    assert response.status_code == 200
    assert "redoc" in response.text.lower()