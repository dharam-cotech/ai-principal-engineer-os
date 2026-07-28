"""FastAPI application entry point."""

from fastapi import FastAPI

from ai_workspace.adapters.openai_chat import OpenAIChatAdapter
from ai_workspace.api.routes import chat, health
from ai_workspace.core.config import Settings
from ai_workspace.services.chat_service import ChatApplicationService

API_PREFIX = "/api/v1"


def create_app(
    *,
    chat_service: ChatApplicationService | None = None,
    settings: Settings | None = None,
) -> FastAPI:
    """Create the AI Workspace API application."""
    app_settings = settings or Settings.from_environment()
    app = FastAPI(title=app_settings.app_name, version=app_settings.app_version)
    app.state.chat_service = chat_service or ChatApplicationService(
        OpenAIChatAdapter(
            api_key=app_settings.openai_api_key,
            model=app_settings.openai_model,
            connect_timeout_seconds=app_settings.openai_connect_timeout_seconds,
            stream_idle_timeout_seconds=app_settings.openai_stream_idle_timeout_seconds,
        )
    )
    app.include_router(health.router, prefix=API_PREFIX)
    app.include_router(chat.router, prefix=API_PREFIX)
    return app


app = create_app()
