"""
Tests for Atlas health readiness endpoints.
"""

from __future__ import annotations

from fastapi.testclient import TestClient


def test_live_endpoint(test_client: TestClient) -> None:
    response = test_client.get("/health/live")

    assert response.status_code == 200

    payload = response.json()

    assert payload["success"] is True
    assert payload["status"] == "alive"


def test_ready_endpoint(test_client: TestClient) -> None:
    response = test_client.get("/health/ready")

    assert response.status_code == 200

    payload = response.json()

    assert payload["success"] is True
    assert payload["status"] == "ready"

    checks = payload["checks"]

    assert checks["application"] == "ok"
    assert "database" in checks
    assert "redis" in checks
    assert "minio" in checks