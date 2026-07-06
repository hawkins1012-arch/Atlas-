"""
Tests for Atlas application lifespan.
"""

from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import app


def test_application_starts_and_stops() -> None:
    """
    Verify the application lifespan executes without errors.
    """
    with TestClient(app) as client:
        response = client.get("/health")

        assert response.status_code == 200