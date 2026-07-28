"""Route tests for the stable chat SSE contract."""

import json
from typing import Any

import pytest
from fastapi.testclient import TestClient

from ai_workspace.main import create_app
from ai_workspace.services.chat_service import (
    ChatApplicationService,
    ChatModelConfigurationError,
    ChatModelRateLimitError,
    ChatModelRequestError,
    ChatModelTimeoutError,
    ChatModelUnavailableError,
)
from tests.fakes import FakeChatModel, FakeChatStream


def _create_client(chat_model: FakeChatModel) -> TestClient:
    service = ChatApplicationService(chat_model)
    return TestClient(create_app(chat_service=service))


def _parse_sse_events(body: str) -> list[tuple[str, dict[str, Any]]]:
    events: list[tuple[str, dict[str, Any]]] = []
    for block in body.strip().split("\n\n"):
        event_name, data_line = block.split("\n")
        events.append((event_name.removeprefix("event: "), json.loads(data_line[6:])))
    return events


def test_chat_stream_preserves_documented_sse_events() -> None:
    """A fake provider preserves Slice 1's public SSE wire contract."""
    stream = FakeChatStream(texts=["Open", "AI"])
    client = _create_client(FakeChatModel(stream=stream))

    response = client.post("/api/v1/chat/stream", json={"message": "Explain SSE."})

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/event-stream")
    assert response.headers["cache-control"] == "no-cache"
    assert response.headers["x-accel-buffering"] == "no"

    events = _parse_sse_events(response.text)
    token_events = [event for event in events if event[0] == "token"]

    assert [event[1]["index"] for event in token_events] == [0, 1]
    assert "".join(event[1]["text"] for event in token_events) == "OpenAI"
    assert events[-1] == ("done", {"token_count": 2})
    assert len([event for event in events if event[0] == "done"]) == 1
    assert stream.closed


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
def test_chat_stream_rejects_invalid_messages_before_provider_setup(
    payload: dict[str, object],
) -> None:
    """Validation rejects bad input before the fake provider can open a stream."""
    chat_model = FakeChatModel()
    client = _create_client(chat_model)

    response = client.post("/api/v1/chat/stream", json=payload)

    assert response.status_code == 422
    assert "message" in response.text
    assert chat_model.messages == []


@pytest.mark.parametrize(
    ("error", "expected_status"),
    [
        (ChatModelConfigurationError(), 503),
        (ChatModelTimeoutError(), 504),
        (ChatModelRateLimitError(), 429),
        (ChatModelUnavailableError(), 503),
        (ChatModelRequestError(), 502),
        (RuntimeError(), 500),
    ],
)
def test_pre_stream_provider_failures_do_not_return_successful_sse(
    error: Exception,
    expected_status: int,
) -> None:
    """Provider setup errors are mapped before StreamingResponse is returned."""
    client = _create_client(FakeChatModel(open_error=error))

    response = client.post("/api/v1/chat/stream", json={"message": "Hello"})

    assert response.status_code == expected_status
    assert not response.headers["content-type"].startswith("text/event-stream")
