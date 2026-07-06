"""
Pagination utilities for Atlas.
"""

from math import ceil

from pydantic import BaseModel, Field


class PaginationParams(BaseModel):
    """Standard pagination request."""

    page: int = Field(default=1, ge=1)
    page_size: int = Field(default=25, ge=1, le=500)

    sort: str = "created_at"
    direction: str = "desc"

    @property
    def offset(self) -> int:
        """Database offset."""
        return (self.page - 1) * self.page_size

    @property
    def limit(self) -> int:
        """Database limit."""
        return self.page_size


class PaginationMetadata(BaseModel):
    """Pagination response metadata."""

    page: int
    page_size: int
    total: int
    total_pages: int
    has_next: bool
    has_previous: bool


def build_pagination(
    *,
    page: int,
    page_size: int,
    total: int,
) -> PaginationMetadata:
    """Build pagination metadata."""

    total_pages = max(1, ceil(total / page_size))

    return PaginationMetadata(
        page=page,
        page_size=page_size,
        total=total,
        total_pages=total_pages,
        has_next=page < total_pages,
        has_previous=page > 1,
    )
