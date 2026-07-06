"""
Atlas Application Entry Point.
"""

from __future__ import annotations

import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.debug import router as debug_router
from app.api.health import router as health_router
from app.api.metrics import router as metrics_router
from app.api.version import router as version_router
from app.core.config import get_settings
from app.core.handlers import register_exception_handlers
from app.core.logging import configure_logging
from app.core.middleware import RequestContextMiddleware
from app.core.responses import SuccessResponse

settings = get_settings()

configure_logging(settings.log_level)

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    logger.info(
        "atlas_startup application=%s version=%s environment=%s",
        settings.app_name,
        settings.app_version,
        settings.environment,
    )

    yield

    logger.info(
        "atlas_shutdown application=%s version=%s environment=%s",
        settings.app_name,
        settings.app_version,
        settings.environment,
    )


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    lifespan=lifespan,
)

app.add_middleware(RequestContextMiddleware)

register_exception_handlers(app)

app.include_router(health_router)
app.include_router(version_router)
app.include_router(metrics_router)
app.include_router(debug_router)


@app.get("/", response_model=SuccessResponse[dict[str, str]])
async def root() -> SuccessResponse[dict[str, str]]:
    return SuccessResponse(
        data={
            "application": settings.app_name,
            "status": "running",
        }
    )