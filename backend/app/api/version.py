"""
Version endpoint for Atlas.
"""

from fastapi import APIRouter

from app.core.config import get_settings

router = APIRouter(tags=["Version"])


@router.get("/version")
async def version() -> dict[str, str]:
    """Return application version information."""
    settings = get_settings()

    return {
        "application": settings.app_name,
        "application_version": settings.app_version,
        "api_version": settings.api_version,
        "environment": settings.environment,
        "git_commit": settings.git_commit,
        "build_date": settings.build_date,
    }