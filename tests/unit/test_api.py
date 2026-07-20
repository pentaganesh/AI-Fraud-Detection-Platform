from fastapi.testclient import TestClient

from backend.api.main import app

client = TestClient(app)


def test_root_endpoint() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health_endpoint() -> None:
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "service": "fraud-detection-api",
        "version": "0.1.0",
    }


def test_screen_high_risk_transaction() -> None:
    response = client.post(
        "/api/v1/screen",
        json={
            "transaction_id": "TXN-1001",
            "amount": 7500,
            "country": "US",
            "is_international": True,
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "transaction_id": "TXN-1001",
        "risk_score": 0.9,
        "decision": "review",
        "reasons": [
            "High transaction amount",
            "International transaction",
        ],
    }


def test_screen_low_risk_transaction() -> None:
    response = client.post(
        "/api/v1/screen",
        json={
            "transaction_id": "TXN-1002",
            "amount": 100,
            "country": "US",
            "is_international": False,
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "transaction_id": "TXN-1002",
        "risk_score": 0.1,
        "decision": "approve",
        "reasons": [],
    }


def test_screen_rejects_negative_amount() -> None:
    response = client.post(
        "/api/v1/screen",
        json={
            "transaction_id": "TXN-1003",
            "amount": -50,
            "country": "US",
            "is_international": False,
        },
    )

    assert response.status_code == 422