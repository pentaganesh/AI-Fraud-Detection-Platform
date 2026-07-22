import json
import logging

from fastapi.testclient import TestClient

from backend.api.main import app
from backend.core.logging import JsonFormatter

client = TestClient(app)


def test_json_formatter() -> None:
    formatter = JsonFormatter()

    record = logging.LogRecord(
        name="test_logger",
        level=logging.INFO,
        pathname=__file__,
        lineno=10,
        msg="test_message",
        args=(),
        exc_info=None,
    )

    record.request_id = "test-request-id"
    record.status_code = 200

    formatted_log = formatter.format(record)
    log_data = json.loads(formatted_log)

    assert log_data["level"] == "INFO"
    assert log_data["logger"] == "test_logger"
    assert log_data["message"] == "test_message"
    assert log_data["request_id"] == "test-request-id"
    assert log_data["status_code"] == 200
    assert "timestamp" in log_data


def test_request_id_is_added_to_response() -> None:
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert "X-Request-ID" in response.headers


def test_existing_request_id_is_preserved() -> None:
    request_id = "customer-request-123"

    response = client.get(
        "/api/v1/health",
        headers={"X-Request-ID": request_id},
    )

    assert response.status_code == 200
    assert response.headers["X-Request-ID"] == request_id