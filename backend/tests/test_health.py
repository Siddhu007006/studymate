"""Tests for the health endpoint."""

from fastapi.testclient import TestClient


def test_health_returns_ok(client: TestClient):
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["service"] == "studymate-backend"


def test_health_returns_request_id(client: TestClient):
    response = client.get("/api/v1/health")
    assert "x-request-id" in response.headers
    assert response.headers["x-request-id"]


def test_health_with_custom_request_id(client: TestClient):
    response = client.get("/api/v1/health", headers={"X-Request-ID": "test-123"})
    assert response.headers["X-Request-ID"] == "test-123"
