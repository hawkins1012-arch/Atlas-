"""
Shared pytest fixtures for Atlas backend tests.
"""

from __future__ import annotations

from collections.abc import Generator

import pytest
from app.main import app
from fastapi.testclient import TestClient


@pytest.fixture
def test_client() -> Generator[TestClient]:
    """
    Shared FastAPI test client.

    The context manager ensures FastAPI lifespan startup/shutdown
    events run during tests.
    """
    with TestClient(app) as client:
        yield client