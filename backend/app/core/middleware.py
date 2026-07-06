"""
Request context middleware for Atlas.
"""

from __future__ import annotations

import logging
from collections.abc import Awaitable, Callable
from time import perf_counter
from uuid import uuid4

from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

from app.core.config import get_settings
from app.core.metrics import metrics_registry
from app.core.request_context import RequestContext, set_request_context

logger = logging.getLogger(__name__)


class RequestContextMiddleware(BaseHTTPMiddleware):
    """Adds request context, security headers, metrics, and request logging."""

    async def dispatch(
        self,
        request: Request,
        call_next: Callable[[Request], Awaitable[Response]],
    ) -> Response:
        settings = get_settings()

        request_id = request.headers.get(
            settings.request_id_header,
            str(uuid4()),
        )

        correlation_id = request.headers.get(
            settings.correlation_id_header,
            request_id,
        )

        set_request_context(
            RequestContext(
                request_id=request_id,
                correlation_id=correlation_id,
            )
        )

        start = perf_counter()

        response = await call_next(request)

        duration_ms = round((perf_counter() - start) * 1000, 2)

        metrics_registry.record_request(
            status_code=response.status_code,
            duration_ms=duration_ms,
        )

        response.headers[settings.request_id_header] = request_id
        response.headers[settings.correlation_id_header] = correlation_id

        #
        # Security Headers
        #
        if settings.enable_security_headers:
            response.headers["X-Content-Type-Options"] = "nosniff"
            response.headers["X-Frame-Options"] = "DENY"
            response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
            response.headers["Permissions-Policy"] = (
                "camera=(), microphone=(), geolocation=()"
            )
            response.headers["Cross-Origin-Opener-Policy"] = "same-origin"
            response.headers["Cross-Origin-Resource-Policy"] = "same-origin"

            if settings.is_production:
                response.headers["Strict-Transport-Security"] = (
                    "max-age=31536000; includeSubDomains"
                )

        logger.info(
            "request_completed method=%s path=%s status_code=%s duration_ms=%s",
            request.method,
            request.url.path,
            response.status_code,
            duration_ms,
        )

        return response