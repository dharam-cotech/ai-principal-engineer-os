"""Tests for mock chat behaviour and its SSE HTTP contract."""

import asyncio
import json
from collections.abc import AsyncIterator
from typing import Any

import pytest
from fastapi.testclient import TestClient

from ai_workspace.api.routes import chat as chat_route
from ai_workspace.main import app
from ai_workspace.services.chat_service import generate_mock_tokens


async def _collect_mock_tokens(message: str) -> list[str]:
    return [token async for token in generate_mock_tokens(message)]


def _parse_sse_events(body: str) -> list[tuple[str, dict[str, Any]]]:
    events: list[tuple[str, dict[str, Any]]] = []
    for block in body.strip().split("\n\n"):
        event_name, data_line = block.split("\n")
        events.append((event_name.removeprefix("event: "), json.loads(data_line[6:])))
    return events


def test_mock_token_generation_is_deterministic() -> None:
    """The application service has no HTTP dependency or timing behaviour."""
    tokens = asyncio.run(_collect_mock_tokens("Explain SSE."))

    assert tokens == ["Mock ", "response ", "for: ", "Explain SSE."]


def test_chat_stream_emits_documented_sse_events() -> None:
    """A valid request receives ordered tokens and one terminal done event."""
    client = TestClient(app)

    response = client.post("/api/v1/chat/stream", json={"message": "Explain SSE."})

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/event-stream")
    assert response.headers["cache-control"] == "no-cache"
    assert response.headers["x-accel-buffering"] == "no"

    events = _parse_sse_events(response.text)
    token_events = [event for event in events if event[0] == "token"]

    assert [event[1]["index"] for event in token_events] == [0, 1, 2, 3]
    assert "".join(event[1]["text"] for event in token_events) == "Mock response for: Explain SSE."
    assert events[-1] == ("done", {"token_count": 4})
    assert len([event for event in events if event[0] == "done"]) == 1


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"message": ""},
        {"message": "   "},
        {"message": 42},
        {"message": "x" * 4_001},
    ],
)
def test_chat_stream_rejects_invalid_messages_before_generation(
    monkeypatch: pytest.MonkeyPatch,
    payload: dict[str, object],
) -> None:
    """Validation rejects bad input before the application service can run."""

    def should_not_be_called(message: str) -> AsyncIterator[str]:
        raise AssertionError(f"mock generation was called for {message!r}")

    monkeypatch.setattr(chat_route, "generate_mock_tokens", should_not_be_called)
    client = TestClient(app)

    response = client.post("/api/v1/chat/stream", json=payload)

    assert response.status_code == 422
    assert "message" in response.text
