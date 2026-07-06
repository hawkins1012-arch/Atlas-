"""
Tests for the Atlas version endpoint.
"""

from __future__ import annotations

from fastapi.testclient import TestClient


def test_version_endpoint(test_client: TestClient) -> None:
    response = test_client.get("/version")

    assert response.status_code == 200

    payload = response.json()

    assert payload["application"] == "Atlas"

    assert "application_version" in payload
    assert "api_version" in payload
    assert "environment" in payload
    assert "git_commit" in payload
    assert "build_date" in payload