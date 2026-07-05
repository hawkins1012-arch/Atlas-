"""
Atlas Application Entry Point.

This module creates and configures the FastAPI application.
"""

from fastapi import FastAPI


def create_app() -> FastAPI:
    """
    Create the Atlas FastAPI application.
    """

    app = FastAPI(
        title="Atlas",
        version="0.1.0",
        description="Construction Project Intelligence Platform",
    )

    @app.get("/")
    async def root() -> dict[str, str]:
        return {
            "application": "Atlas",
            "status": "running",
            "version": "0.1.0",
        }

    return app


app = create_app()