"""
Request context middleware for Atlas.
"""

from collections.abc import Awaitable, Callable

from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

from app.core.config import get_settings
from app.core.logging import (
    correlation_id_context,
    new_request_id,
    request_id_context,
)


class RequestContextMiddleware(BaseHTTPMiddleware):
    """Adds request and correlation IDs to every request."""

    async def dispatch(
        self,
        request: Request,
        call_next: Callable[[Request], Awaitable[Response]],
    ) -> Response:
        settings = get_settings()

        request_id = request.headers.get(
            settings.request_id_header,
            new_request_id(),
        )

        correlation_id = request.headers.get(
            settings.correlation_id_header,
            request_id,
        )

        request_id_context.set(request_id)
        correlation_id_context.set(correlation_id)

        response = await call_next(request)

        response.headers[settings.request_id_header] = request_id
        response.headers[settings.correlation_id_header] = correlation_id

        return response
    