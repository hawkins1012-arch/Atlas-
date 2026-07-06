"""
Metrics endpoints for Atlas.
"""

from __future__ import annotations

from fastapi import APIRouter

from app.core.metrics import metrics_registry

router = APIRouter(tags=["Metrics"])


@router.get("/metrics")
async def metrics() -> dict[str, object]:
    snapshot = metrics_registry.snapshot()

    return {
        "success": True,
        "metrics": {
            "uptime_seconds": snapshot.uptime_seconds,
            "total_requests": snapshot.total_requests,
            "requests_by_status_code": snapshot.requests_by_status_code,
            "average_duration_ms": snapshot.average_duration_ms,
        },
    }
