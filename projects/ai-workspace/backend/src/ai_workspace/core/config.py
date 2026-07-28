"""Minimal application configuration."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Settings:
    """Static configuration required by the first vertical slice."""

    app_name: str = "AI Workspace API"
    app_version: str = "0.1.0"


settings = Settings()
