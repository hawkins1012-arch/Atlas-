"""
Tests for the Atlas health endpoint.
"""

from __future__ import annotations

from fastapi.testclient import TestClient


def test_health_endpoint_returns_success(test_client: TestClient) -> None:
    """
    Verify the health endpoint responds successfully.
    """
    response = test_client.get("/health")

    assert response.status_code == 200

    payload = response.json()

    assert isinstance(payload, dict)
    assert payload["success"] is True
    assert payload["status"] == "ok"

    assert isinstance(payload.get("service"), str)
    assert payload["service"]

    assert isinstance(payload.get("version"), str)
    assert payload["version"]