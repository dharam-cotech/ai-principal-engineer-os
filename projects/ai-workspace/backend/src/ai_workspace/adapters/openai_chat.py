"""OpenAI Responses API adapter for the chat model port."""

import asyncio
import logging
from collections.abc import AsyncIterator, Callable
from typing import Any

import httpx
from openai import (
    APIConnectionError,
    APIError,
    APIStatusError,
    APITimeoutError,
    AsyncOpenAI,
    AuthenticationError,
    BadRequestError,
    PermissionDeniedError,
    RateLimitError,
)

from ai_workspace.services.chat_service import (
    ChatModelConfigurationError,
    ChatModelError,
    ChatModelPort,
    ChatModelRateLimitError,
    ChatModelRequestError,
    ChatModelStream,
    ChatModelTimeoutError,
    ChatModelUnavailableError,
    ChatModelUnexpectedError,
    TextDelta,
    Usage,
)

AsyncClientFactory = Callable[..., Any]
logger = logging.getLogger(__name__)


class OpenAIChatAdapter(ChatModelPort):
    """Open one Responses API stream with zero automatic retries."""

    def __init__(
        self,
        *,
        api_key: str | None,
        model: str | None,
        connect_timeout_seconds: float,
        stream_idle_timeout_seconds: float,
        client_factory: AsyncClientFactory = AsyncOpenAI,
    ) -> None:
        self._api_key = api_key
        self._model = model
        self._connect_timeout_seconds = connect_timeout_seconds
        self._stream_idle_timeout_seconds = stream_idle_timeout_seconds
        self._client_factory = client_factory

    async def open_stream(self, message: str) -> ChatModelStream:
        """Establish the upstream response before local SSE construction."""
        self._validate_configuration()
        client = self._client_factory(
            api_key=self._api_key,
            timeout=httpx.Timeout(
                connect=self._connect_timeout_seconds,
                read=self._stream_idle_timeout_seconds,
                write=self._connect_timeout_seconds,
                pool=self._connect_timeout_seconds,
            ),
            max_retries=0,
        )
        try:
            stream = await client.responses.create(
                model=self._model,
                input=message,
                stream=True,
            )
        except asyncio.CancelledError:
            try:
                await client.close()
            except (asyncio.CancelledError, Exception):  # noqa: BLE001
                logger.error("openai setup cleanup failed category=cleanup")
            raise
        except Exception as error:
            try:
                await client.close()
            except (asyncio.CancelledError, Exception):  # noqa: BLE001
                logger.error("openai setup cleanup failed category=cleanup")
            raise _translate_openai_error(error) from error
        return OpenAIChatStream(stream=stream, client=client)

    def _validate_configuration(self) -> None:
        if not self._api_key or not self._model:
            raise ChatModelConfigurationError()
        if self._connect_timeout_seconds <= 0 or self._stream_idle_timeout_seconds <= 0:
            raise ChatModelConfigurationError()


class OpenAIChatStream(ChatModelStream):
    """Translate official SDK stream events into application values."""

    def __init__(self, *, stream: Any, client: Any) -> None:
        self._stream = stream
        self._client = client
        self._usage: Usage | None = None
        self._closed = False

    @property
    def usage(self) -> Usage | None:
        return self._usage

    async def __aiter__(self) -> AsyncIterator[TextDelta]:
        try:
            async for event in self._stream:
                if event.type == "response.output_text.delta" and event.delta:
                    yield TextDelta(text=event.delta)
                elif event.type == "response.completed":
                    self._usage = _usage_from_response(event.response)
                elif event.type == "error":
                    raise ChatModelUnavailableError()
        except Exception as error:
            if isinstance(error, ChatModelUnavailableError):
                raise
            raise _translate_openai_error(error) from error

    async def close(self) -> None:
        """Close both the SDK stream and its request-scoped client once."""
        if self._closed:
            return
        self._closed = True
        cleanup_error: Exception | None = None
        cancellation_error: asyncio.CancelledError | None = None
        try:
            await self._stream.close()
        except asyncio.CancelledError as error:
            cancellation_error = error
        except Exception as error:  # noqa: BLE001
            cleanup_error = error
        try:
            await self._client.close()
        except asyncio.CancelledError as error:
            cancellation_error = error
        except Exception as error:  # noqa: BLE001
            if cleanup_error is None:
                cleanup_error = error
        if cleanup_error is not None or cancellation_error is not None:
            logger.error("openai stream cleanup failed category=cleanup")
        if cancellation_error is not None:
            raise cancellation_error
        if cleanup_error is not None:
            raise _translate_openai_error(cleanup_error) from cleanup_error


def _usage_from_response(response: Any) -> Usage | None:
    usage = getattr(response, "usage", None)
    if usage is None:
        return None
    return Usage(
        input_tokens=getattr(usage, "input_tokens", None),
        output_tokens=getattr(usage, "output_tokens", None),
        total_tokens=getattr(usage, "total_tokens", None),
    )


def _translate_openai_error(error: Exception) -> ChatModelError:
    if isinstance(error, (AuthenticationError, PermissionDeniedError)):
        return ChatModelConfigurationError()
    if isinstance(error, APITimeoutError):
        return ChatModelTimeoutError()
    if isinstance(error, RateLimitError):
        return ChatModelRateLimitError()
    if isinstance(error, BadRequestError):
        return ChatModelRequestError()
    if isinstance(error, (APIConnectionError, APIStatusError, APIError)):
        return ChatModelUnavailableError()
    return ChatModelUnexpectedError()
