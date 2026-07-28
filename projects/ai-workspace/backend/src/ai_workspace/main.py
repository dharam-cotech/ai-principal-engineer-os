"""FastAPI application entry point."""

from fastapi import FastAPI

from ai_workspace.api.routes import chat, health
from ai_workspace.core.config import settings

API_PREFIX = "/api/v1"


def create_app() -> FastAPI:
    """Create the AI Workspace API application."""
    app = FastAPI(title=settings.app_name, version=settings.app_version)
    app.include_router(health.router, prefix=API_PREFIX)
    app.include_router(chat.router, prefix=API_PREFIX)
    return app


app = create_app()
