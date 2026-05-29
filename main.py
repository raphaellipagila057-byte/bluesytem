"""Application entry point for Blue Assistant."""

import uvicorn
from fastapi import FastAPI

from .api import create_api_app
from .background import BackgroundService
from .database import initialize_database


def create_app() -> FastAPI:
    """Create the FastAPI application and initialize startup events."""
    app = create_api_app()

    @app.on_event("startup")
    async def startup_event() -> None:
        initialize_database()
        service = BackgroundService()
        service.start()

    return app


def run_app() -> None:
    """Run the assistant backend with Uvicorn."""
    app = create_app()
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")


if __name__ == "__main__":
    run_app()
