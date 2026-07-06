"""
Standard API response models.
"""

from pydantic import BaseModel


class SuccessResponse[T](BaseModel):
    """Standard successful response."""

    success: bool = True
    data: T


class PaginatedResponse[T](BaseModel):
    """Standard paginated response."""

    success: bool = True
    data: list[T]
    page: int
    page_size: int
    total: int
    total_pages: int
    has_next: bool
    has_previous: bool


class ErrorDetail(BaseModel):
    """Standard API error detail."""

    code: str
    message: str
    request_id: str | None = None
    details: dict[str, object] | None = None


class ErrorResponse(BaseModel):
    """Standard API error response."""

    success: bool = False
    error: ErrorDetail