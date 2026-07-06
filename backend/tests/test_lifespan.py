"""
Tests for Atlas application lifespan.
"""

from __future__ import annotations

from app.main import app
from fastapi.testclient import TestClient


def test_application_starts_and_stops() -> None:
    """
    Verify the application lifespan executes without errors.
    """
    with TestClient(app) as client:
        response = client.get("/health")

        assert response.status_code == 200