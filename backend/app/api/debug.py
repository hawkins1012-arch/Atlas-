"""
Debug endpoints used during backend validation.

These are used only during backend validation and will be removed before Release 1.0.
"""

from fastapi import APIRouter

from app.core.exceptions import ResourceNotFound

router = APIRouter(tags=["Debug"])


@router.get("/debug/error")
async def debug_error() -> None:
    """Raise a test error to validate exception handling."""
    raise ResourceNotFound("Debug resource not found")