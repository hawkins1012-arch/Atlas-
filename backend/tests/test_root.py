"""
Tests for the Atlas root endpoint.
"""

from __future__ import annotations

from fastapi.testclient import TestClient


def test_root_endpoint(test_client: TestClient) -> None:
    response = test_client.get("/")

    assert response.status_code == 200

    payload = response.json()

    assert payload["success"] is True
    assert payload["data"]["application"] == "Atlas"
    assert payload["data"]["status"] == "running"