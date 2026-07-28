"""Network-free tests for the OpenAI SDK adapter."""

import asyncio
from types import SimpleNamespace
from typing import Any

import pytest

from ai_workspace.adapters.openai_chat import OpenAIChatAdapter
from ai_workspace.services.chat_service import ChatModelConfigurationError


class FakeSDKStream:
    """Minimal async OpenAI SDK stream substitute."""

    def __init__(self, events: list[Any]) -> None:
        self._events = events
        self.closed = False

    def __aiter__(self):
        return self._iterate()

    async def _iterate(self):
        for event in self._events:
            yield event

    async def close(self) -> None:
        self.closed = True


class FakeResponses:
    """Records the adapter request and returns a configured SDK stream."""

    def __init__(self, stream: FakeSDKStream) -> None:
        self._stream = stream
        self.request: dict[str, Any] | None = None

    async def create(self, **kwargs: Any) -> FakeSDKStream:
        self.request = kwargs
        return self._stream


class FakeAsyncOpenAI:
    """Minimal asynchronous SDK client substitute with close evidence."""

    def __init__(self, stream: FakeSDKStream, **kwargs: Any) -> None:
        self.constructor_kwargs = kwargs
        self.responses = FakeResponses(stream)
        self.closed = False

    async def close(self) -> None:
        self.closed = True


def test_openai_adapter_translates_deltas_usage_and_cleanup() -> None:
    """The adapter owns SDK events while exposing provider-neutral values."""
    sdk_stream = FakeSDKStream(
        [
            SimpleNamespace(type="response.output_text.delta", delta="Open"),
            SimpleNamespace(type="response.output_text.delta", delta="AI"),
            SimpleNamespace(
                type="response.completed",
                response=SimpleNamespace(
                    usage=SimpleNamespace(
                        input_tokens=3,
                        output_tokens=2,
                        total_tokens=5,
                    )
                ),
            ),
        ]
    )
    captured_client: FakeAsyncOpenAI | None = None

    def client_factory(**kwargs: Any) -> FakeAsyncOpenAI:
        nonlocal captured_client
        captured_client = FakeAsyncOpenAI(sdk_stream, **kwargs)
        return captured_client

    adapter = OpenAIChatAdapter(
        api_key="test-only",
        model="test-model",
        connect_timeout_seconds=10.0,
        stream_idle_timeout_seconds=60.0,
        client_factory=client_factory,
    )

    async def consume() -> tuple[list[str], Any]:
        stream = await adapter.open_stream("No network request")
        deltas = [delta.text async for delta in stream]
        await stream.close()
        return deltas, stream.usage

    deltas, usage = asyncio.run(consume())

    assert deltas == ["Open", "AI"]
    assert usage is not None
    assert usage.total_tokens == 5
    assert captured_client is not None
    assert captured_client.constructor_kwargs["max_retries"] == 0
    assert captured_client.responses.request == {
        "model": "test-model",
        "input": "No network request",
        "stream": True,
    }
    assert sdk_stream.closed
    assert captured_client.closed


def test_openai_adapter_requires_key_and_model_before_sdk_creation() -> None:
    """Missing environment-backed configuration becomes a safe application error."""
    adapter = OpenAIChatAdapter(
        api_key=None,
        model=None,
        connect_timeout_seconds=10.0,
        stream_idle_timeout_seconds=60.0,
    )

    with pytest.raises(ChatModelConfigurationError):
        asyncio.run(adapter.open_stream("No network request"))
