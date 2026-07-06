from fastapi import FastAPI

from app.api.health import router as health_router
from app.api.version import router as version_router

app = FastAPI(
    title="Atlas",
    version="1.3.0",
)

app.include_router(health_router)
app.include_router(version_router)


@app.get("/")
async def root():
    return {
        "application": "Atlas",
        "status": "running",
    }