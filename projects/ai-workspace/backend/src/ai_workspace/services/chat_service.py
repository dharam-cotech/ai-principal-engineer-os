"""Provider-independent chat application logic."""

import asyncio
import logging
from collections.abc import AsyncIterator
from dataclasses import dataclass
from time import perf_counter
from typing import Protocol

logger = logging.getLogger(__name__)


@dataclass(frozen=True, slots=True)
class TextDelta:
    """One ordered text fragment from a model stream."""

    text: str


@dataclass(frozen=True, slots=True)
class Usage:
    """Optional provider-supplied token usage."""

    input_tokens: int | None
    output_tokens: int | None
    total_tokens: int | None


class ChatModelError(Exception):
    """Base class for safe provider-independent model failures."""

    category = "unexpected"


class ChatModelConfigurationError(ChatModelError):
    """Required provider configuration is unavailable or invalid."""

    category = "configuration"


class ChatModelTimeoutError(ChatModelError):
    """The provider could not establish or continue a stream in time."""

    category = "timeout"


class ChatModelRateLimitError(ChatModelError):
    """The provider rejected the request for capacity reasons."""

    category = "rate_limit"


class ChatModelUnavailableError(ChatModelError):
    """The provider or network path is unavailable."""

    category = "unavailable"


class ChatModelRequestError(ChatModelError):
    """The provider rejected a valid local request."""

    category = "request_rejected"


class ChatModelUnexpectedError(ChatModelError):
    """An unexpected pre-stream failure that must not expose implementation details."""

    category = "unexpected"


class ChatModelStream(Protocol):
    """A provider-neutral model stream with explicit cleanup."""

    @property
    def usage(self) -> Usage | None:
        """Return terminal usage when the provider made it available."""

    def __aiter__(self) -> AsyncIterator[TextDelta]:
        """Yield ordered text deltas."""

    async def close(self) -> None:
        """Release upstream resources exactly once."""


class ChatModelPort(Protocol):
    """The only model capability required by the current chat use case."""

    async def open_stream(self, message: str) -> ChatModelStream:
        """Establish a provider stream before client SSE bytes are written."""


class ChatApplicationService:
    """Coordinate the chat use case without HTTP or SDK dependencies."""

    def __init__(self, chat_model: ChatModelPort) -> None:
        self._chat_model = chat_model

    async def open_stream(self, message: str) -> ChatModelStream:
        """Open a model stream and safely record setup latency."""
        started_at = perf_counter()
        try:
            stream = await self._chat_model.open_stream(message)
        except ChatModelError as error:
            logger.warning("chat stream open failed category=%s", error.category)
            raise
        except Exception as error:
            logger.error("chat stream open failed category=unexpected")
            raise ChatModelUnexpectedError() from error

        logger.info(
            "chat stream opened elapsed_ms=%d",
            int((perf_counter() - started_at) * 1_000),
        )
        return stream

    async def stream_text(self, stream: ChatModelStream) -> AsyncIterator[str]:
        """Yield text while recording safe lifecycle data and ensuring cleanup."""
        started_at = perf_counter()
        token_count = 0
        first_token_recorded = False
        completed = False
        primary_error: BaseException | None = None
        try:
            async for delta in stream:
                if not first_token_recorded:
                    first_token_recorded = True
                    logger.info(
                        "chat stream first_token elapsed_ms=%d",
                        int((perf_counter() - started_at) * 1_000),
                    )
                token_count += 1
                yield delta.text
            completed = True
        except asyncio.CancelledError as error:
            primary_error = error
            logger.info("chat stream cancelled token_count=%d", token_count)
            raise
        except ChatModelError as error:
            primary_error = error
            logger.warning(
                "chat stream failed category=%s token_count=%d",
                error.category,
                token_count,
            )
            raise
        except Exception as error:
            primary_error = error
            logger.error("chat stream failed category=unexpected token_count=%d", token_count)
            raise
        finally:
            try:
                await stream.close()
            except asyncio.CancelledError:
                logger.error("chat stream cleanup failed category=cleanup")
                if primary_error is None:
                    raise
            except Exception as cleanup_error:
                logger.error("chat stream cleanup failed category=cleanup")
                if primary_error is None:
                    raise ChatModelUnexpectedError() from cleanup_error
            if completed:
                usage = stream.usage
                logger.info(
                    "chat stream completed elapsed_ms=%d token_count=%d input_tokens=%s output_tokens=%s total_tokens=%s",
                    int((perf_counter() - started_at) * 1_000),
                    token_count,
                    usage.input_tokens if usage else None,
                    usage.output_tokens if usage else None,
                    usage.total_tokens if usage else None,
                )
