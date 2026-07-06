"""
Temporary debug endpoints.

These are used only during backend validation and
will be removed before Release 1.0.
"""

from fastapi import APIRouter

from app.core.exceptions import ResourceNotFound

router = APIRouter(tags=["Debug"])


@router.get("/debug/error")
async def debug_error():
    """Raise a test exception."""
    raise ResourceNotFound("This is a test exception.")