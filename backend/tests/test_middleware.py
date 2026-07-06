"""
Tests for Atlas request context middleware.
"""

from __future__ import annotations

from fastapi.testclient import TestClient


def test_request_and_correlation_headers(
    test_client: TestClient,
) -> None:
    """
    Atlas should always return request and correlation IDs.
    """

    response = test_client.get("/health")

    assert response.status_code == 200

    assert "X-Request-ID" in response.headers
    assert "X-Correlation-ID" in response.headers

    assert response.headers["X-Request-ID"]
    assert response.headers["X-Correlation-ID"]


def test_custom_request_and_correlation_ids(
    test_client: TestClient,
) -> None:
    """
    Incoming IDs should propagate unchanged.
    """

    response = test_client.get(
        "/health",
        headers={
            "X-Request-ID": "atlas-request-123",
            "X-Correlation-ID": "atlas-correlation-456",
        },
    )

    assert response.status_code == 200

    assert response.headers["X-Request-ID"] == "atlas-request-123"
    assert response.headers["X-Correlation-ID"] == "atlas-correlation-456"


def test_security_headers(
    test_client: TestClient,
) -> None:
    """
    Security headers should always be present.
    """

    response = test_client.get("/health")

    headers = response.headers

    assert headers["X-Content-Type-Options"] == "nosniff"
    assert headers["X-Frame-Options"] == "DENY"

    assert "Referrer-Policy" in headers
    assert "Permissions-Policy" in headers
    assert "Cross-Origin-Opener-Policy" in headers
    assert "Cross-Origin-Resource-Policy" in headers