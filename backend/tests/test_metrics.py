"""
Tests for Atlas metrics endpoint.
"""

from __future__ import annotations

from fastapi.testclient import TestClient


def test_metrics_endpoint(test_client: TestClient) -> None:
    response = test_client.get("/metrics")

    assert response.status_code == 200

    payload = response.json()

    assert payload["success"] is True

    metrics = payload["metrics"]

    assert "uptime_seconds" in metrics
    assert "total_requests" in metrics
    assert "requests_by_status_code" in metrics
    assert "average_duration_ms" in metrics

    assert isinstance(metrics["uptime_seconds"], (int, float))
    assert isinstance(metrics["total_requests"], int)
    assert isinstance(metrics["requests_by_status_code"], dict)