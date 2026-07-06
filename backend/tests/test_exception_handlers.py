"""
Tests for Atlas exception handlers.
"""

from __future__ import annotations

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.core.exceptions import ResourceNotFound
from app.core.handlers import register_exception_handlers


def build_test_app() -> TestClient:
    app = FastAPI()

    register_exception_handlers(app)

    @app.get("/atlas-error")
    async def atlas_error() -> None:
        raise ResourceNotFound("Document not found")

    @app.get("/unexpected-error")
    async def unexpected_error() -> None:
        raise RuntimeError("Boom")

    return TestClient(app, raise_server_exceptions=False)


def test_atlas_error_handler() -> None:
    client = build_test_app()

    response = client.get("/atlas-error")

    assert response.status_code == 404

    payload = response.json()

    assert payload["error"]["code"] == "resource_not_found"
    assert payload["error"]["message"] == "Document not found"
    assert "request_id" in payload["error"]


def test_unexpected_error_handler() -> None:
    client = build_test_app()

    response = client.get("/unexpected-error")

    assert response.status_code == 500

    payload = response.json()

    assert payload["error"]["code"] == "internal_server_error"
    assert payload["error"]["message"] == "An unexpected error occurred."
    assert "request_id" in payload["error"]