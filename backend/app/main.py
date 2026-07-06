from fastapi import FastAPI

from app.api.health import router as health_router
from app.api.version import router as version_router
from app.core.config import get_settings
from app.core.handlers import register_exception_handlers
from app.core.responses import SuccessResponse

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
)

register_exception_handlers(app)

app.include_router(health_router)
app.include_router(version_router)


@app.get("/", response_model=SuccessResponse[dict[str, str]])
async def root():
    return SuccessResponse(
        data={
            "application": settings.app_name,
            "status": "running",
        }
    )