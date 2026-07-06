"""
Health check endpoints for Atlas.
"""

from __future__ import annotations

from fastapi import APIRouter

from app.core.config import get_settings

router = APIRouter(tags=["Health"])


@router.get("/health")
async def health() -> dict[str, object]:
    settings = get_settings()

    return {
        "success": True,
        "status": "ok",
        "service": settings.app_name,
        "version": settings.app_version,
        "environment": settings.environment,
    }


@router.get("/health/live")
async def live() -> dict[str, object]:
    return {
        "success": True,
        "status": "alive",
    }


@router.get("/health/ready")
async def ready() -> dict[str, object]:
    return {
        "success": True,
        "status": "ready",
        "checks": {
            "application": "ok",
            "database": "not_checked_yet",
            "redis": "not_checked_yet",
            "minio": "not_checked_yet",
        },
    }