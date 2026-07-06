"""
Global exception handlers for Atlas.
"""

from __future__ import annotations

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core.exceptions import AtlasError
from app.core.request_context import get_request_id
from app.core.responses import ErrorDetail, ErrorResponse


def register_exception_handlers(app: FastAPI) -> None:
    """Register global exception handlers."""

    @app.exception_handler(AtlasError)
    async def atlas_error_handler(
        request: Request,
        exc: AtlasError,
    ) -> JSONResponse:
        return JSONResponse(
            status_code=exc.status_code,
            content=ErrorResponse(
                error=ErrorDetail(
                    code=exc.error_code,
                    message=exc.message,
                    request_id=get_request_id(),
                    details=exc.details,
                )
            ).model_dump(),
        )

    @app.exception_handler(Exception)
    async def unexpected_error_handler(
        request: Request,
        exc: Exception,
    ) -> JSONResponse:
        return JSONResponse(
            status_code=500,
            content=ErrorResponse(
                error=ErrorDetail(
                    code="internal_server_error",
                    message="An unexpected error occurred.",
                    request_id=get_request_id(),
                )
            ).model_dump(),
        )