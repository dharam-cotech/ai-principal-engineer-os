"""Network-free tests for the OpenAI SDK adapter."""

import asyncio
from types import SimpleNamespace
from typing import Any

import httpx
import pytest
from openai import (
    APIConnectionError,
    APITimeoutError,
    AuthenticationError,
    BadRequestError,
    PermissionDeniedError,
    RateLimitError,
)

from ai_workspace.adapters.openai_chat import OpenAIChatAdapter
from ai_workspace.services.chat_service import (
    ChatApplicationService,
    ChatModelConfigurationError,
    ChatModelRateLimitError,
    ChatModelRequestError,
    ChatModelTimeoutError,
    ChatModelUnavailableError,
    ChatModelUnexpectedError,
)


class FakeSDKStream:
    """Minimal async OpenAI SDK stream substitute."""

    def __init__(
        self,
        events: list[Any],
        *,
        iteration_error: Exception | None = None,
        close_error: Exception | None = None,
    ) -> None:
        self._events = events
        self._iteration_error = iteration_error
        self._close_error = close_error
        self.closed = False
        self.close_calls = 0

    def __aiter__(self):
        return self._iterate()

    async def _iterate(self):
        for event in self._events:
            yield event
        if self._iteration_error is not None:
            raise self._iteration_error

    async def close(self) -> None:
        self.close_calls += 1
        self.closed = True
        if self._close_error is not None:
            raise self._close_error


class FakeResponses:
    """Records the adapter request and returns a configured SDK stream."""

    def __init__(self, stream: FakeSDKStream, create_error: Exception | None = None) -> None:
        self._stream = stream
        self._create_error = create_error
        self.request: dict[str, Any] | None = None

    async def create(self, **kwargs: Any) -> FakeSDKStream:
        self.request = kwargs
        if self._create_error is not None:
            raise self._create_error
        return self._stream


class FakeAsyncOpenAI:
    """Minimal asynchronous SDK client substitute with close evidence."""

    def __init__(
        self,
        stream: FakeSDKStream,
        *,
        create_error: Exception | None = None,
        close_error: Exception | None = None,
        **kwargs: Any,
    ) -> None:
        self.constructor_kwargs = kwargs
        self.responses = FakeResponses(stream, create_error)
        self._close_error = close_error
        self.closed = False
        self.close_calls = 0

    async def close(self) -> None:
        self.close_calls += 1
        self.closed = True
        if self._close_error is not None:
            raise self._close_error


def _response(status_code: int) -> httpx.Response:
    return httpx.Response(
        status_code,
        request=httpx.Request("POST", "https://api.example.test/responses"),
    )


def _adapter_for_client(client: FakeAsyncOpenAI) -> OpenAIChatAdapter:
    return OpenAIChatAdapter(
        api_key="test-only",
        model="test-model",
        connect_timeout_seconds=10.0,
        stream_idle_timeout_seconds=60.0,
        client_factory=lambda **_: client,
    )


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


@pytest.mark.parametrize(
    ("sdk_error", "application_error"),
    [
        (
            AuthenticationError("authentication failed", response=_response(401), body=None),
            ChatModelConfigurationError,
        ),
        (
            PermissionDeniedError("permission denied", response=_response(403), body=None),
            ChatModelConfigurationError,
        ),
        (
            APITimeoutError(httpx.Request("POST", "https://api.example.test/responses")),
            ChatModelTimeoutError,
        ),
        (
            RateLimitError("rate limited", response=_response(429), body=None),
            ChatModelRateLimitError,
        ),
        (
            BadRequestError("bad request", response=_response(400), body=None),
            ChatModelRequestError,
        ),
        (
            APIConnectionError(request=httpx.Request("POST", "https://api.example.test/responses")),
            ChatModelUnavailableError,
        ),
        (RuntimeError("unknown infrastructure failure"), ChatModelUnexpectedError),
    ],
)
def test_openai_adapter_translates_setup_errors(
    sdk_error: Exception,
    application_error: type[Exception],
) -> None:
    """No OpenAI or infrastructure exception escapes the adapter boundary."""
    client = FakeAsyncOpenAI(FakeSDKStream([]), create_error=sdk_error)
    adapter = _adapter_for_client(client)

    with pytest.raises(application_error):
        asyncio.run(adapter.open_stream("No network request"))

    assert client.closed
    assert client.close_calls == 1


def test_mid_stream_sdk_failure_translates_and_cleanup_preserves_it() -> None:
    """A provider failure remains primary even when cleanup also fails."""
    sdk_stream = FakeSDKStream(
        [SimpleNamespace(type="response.output_text.delta", delta="partial")],
        iteration_error=APIConnectionError(
            request=httpx.Request("POST", "https://api.example.test/responses")
        ),
        close_error=RuntimeError("stream cleanup failure"),
    )
    client = FakeAsyncOpenAI(sdk_stream, close_error=RuntimeError("client cleanup failure"))
    service = ChatApplicationService(_adapter_for_client(client))

    async def consume() -> None:
        stream = await service.open_stream("No network request")
        async for _ in service.stream_text(stream):
            pass

    with pytest.raises(ChatModelUnavailableError):
        asyncio.run(consume())

    assert sdk_stream.close_calls == 1
    assert client.close_calls == 1


def test_setup_cleanup_failure_does_not_mask_provider_failure() -> None:
    """A failed client close cannot replace the primary setup failure."""
    client = FakeAsyncOpenAI(
        FakeSDKStream([]),
        create_error=APIConnectionError(
            request=httpx.Request("POST", "https://api.example.test/responses")
        ),
        close_error=RuntimeError("client cleanup failure"),
    )
    adapter = _adapter_for_client(client)

    with pytest.raises(ChatModelUnavailableError):
        asyncio.run(adapter.open_stream("No network request"))

    assert client.close_calls == 1


def test_openai_stream_close_is_idempotent() -> None:
    """Explicit duplicate cleanup closes SDK resources exactly once."""
    sdk_stream = FakeSDKStream([])
    client = FakeAsyncOpenAI(sdk_stream)
    adapter = _adapter_for_client(client)

    async def close_twice() -> None:
        stream = await adapter.open_stream("No network request")
        await stream.close()
        await stream.close()

    asyncio.run(close_twice())

    assert sdk_stream.close_calls == 1
    assert client.close_calls == 1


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
