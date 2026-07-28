"""Environment-backed application configuration."""

import os
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Settings:
    """Configuration required by the first provider-backed vertical slice."""

    app_name: str = "AI Workspace API"
    app_version: str = "0.1.0"
    openai_api_key: str | None = None
    openai_model: str | None = None
    openai_connect_timeout_seconds: float = 10.0
    openai_stream_idle_timeout_seconds: float = 60.0

    @classmethod
    def from_environment(cls) -> "Settings":
        """Load settings without printing or validating secret values."""
        return cls(
            openai_api_key=os.getenv("OPENAI_API_KEY"),
            openai_model=os.getenv("OPENAI_MODEL"),
            openai_connect_timeout_seconds=_read_positive_float(
                "OPENAI_CONNECT_TIMEOUT_SECONDS", 10.0
            ),
            openai_stream_idle_timeout_seconds=_read_positive_float(
                "OPENAI_STREAM_IDLE_TIMEOUT_SECONDS", 60.0
            ),
        )


def _read_positive_float(name: str, default: float) -> float:
    """Return a positive environment value or an invalid-configuration sentinel."""
    value = os.getenv(name)
    if value is None:
        return default
    try:
        parsed_value = float(value)
    except ValueError:
        return 0.0
    return parsed_value if parsed_value > 0 else 0.0
