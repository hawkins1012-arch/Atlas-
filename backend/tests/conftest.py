"""
Shared pytest fixtures for Atlas backend tests.
"""

from __future__ import annotations

from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def test_client() -> Generator[TestClient, None, None]:
    """
    Shared FastAPI test client.

    The context manager ensures FastAPI lifespan startup/shutdown
    events run during tests.
    """
    with TestClient(app) as client:
        yield client