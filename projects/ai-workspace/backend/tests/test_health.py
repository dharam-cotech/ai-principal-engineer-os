"""Tests for the health endpoint."""

from fastapi.testclient import TestClient

from ai_workspace.main import app


def test_health_returns_process_status() -> None:
    """The health endpoint exposes the documented process-health contract."""
    client = TestClient(app)

    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("application/json")
    assert response.json() == {"status": "ok"}
