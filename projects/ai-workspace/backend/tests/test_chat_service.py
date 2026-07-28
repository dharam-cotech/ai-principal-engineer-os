"""Tests for provider-independent chat lifecycle behaviour."""

import asyncio
import logging

import pytest

from ai_workspace.services.chat_service import (
    ChatApplicationService,
    ChatModelUnavailableError,
    ChatModelUnexpectedError,
    Usage,
)
from tests.fakes import FakeChatModel, FakeChatStream


def test_chat_service_records_usage_without_logging_message(caplog: pytest.LogCaptureFixture) -> None:
    """Safe lifecycle logging contains usage but not user-provided content."""
    user_message = "do-not-log-this-message"
    stream = FakeChatStream(
        texts=["Hello"],
        usage=Usage(input_tokens=3, output_tokens=1, total_tokens=4),
    )
    service = ChatApplicationService(FakeChatModel(stream=stream))

    async def consume() -> list[str]:
        opened_stream = await service.open_stream(user_message)
        return [text async for text in service.stream_text(opened_stream)]

    caplog.set_level(logging.INFO)

    assert asyncio.run(consume()) == ["Hello"]
    assert stream.closed
    assert user_message not in caplog.text
    assert "total_tokens=4" in caplog.text


def test_cleanup_failure_does_not_mask_provider_failure(
    caplog: pytest.LogCaptureFixture,
) -> None:
    """The original provider failure remains observable after failed cleanup."""
    stream = FakeChatStream(
        texts=[],
        error=ChatModelUnavailableError(),
        close_error=RuntimeError("cleanup failed"),
    )
    service = ChatApplicationService(FakeChatModel(stream=stream))

    async def consume() -> None:
        opened_stream = await service.open_stream("No logging of this message")
        async for _ in service.stream_text(opened_stream):
            pass

    caplog.set_level(logging.INFO)

    with pytest.raises(ChatModelUnavailableError):
        asyncio.run(consume())

    assert stream.close_calls == 1
    assert "chat stream cleanup failed category=cleanup" in caplog.text
    assert "No logging of this message" not in caplog.text


def test_cleanup_failure_becomes_safe_error_after_success() -> None:
    """A successful stream cannot silently ignore a cleanup failure."""
    stream = FakeChatStream(texts=["done"], close_error=RuntimeError("cleanup failed"))
    service = ChatApplicationService(FakeChatModel(stream=stream))

    async def consume() -> list[str]:
        opened_stream = await service.open_stream("No network request")
        return [text async for text in service.stream_text(opened_stream)]

    with pytest.raises(ChatModelUnexpectedError):
        asyncio.run(consume())

    assert stream.close_calls == 1


def test_cleanup_failure_does_not_mask_unexpected_iteration_failure() -> None:
    """An iteration failure remains primary even when cleanup also fails."""
    stream = FakeChatStream(
        texts=[],
        error=RuntimeError("iteration failed"),
        close_error=RuntimeError("cleanup failed"),
    )
    service = ChatApplicationService(FakeChatModel(stream=stream))

    async def consume() -> None:
        opened_stream = await service.open_stream("No network request")
        async for _ in service.stream_text(opened_stream):
            pass

    with pytest.raises(RuntimeError, match="iteration failed"):
        asyncio.run(consume())

    assert stream.close_calls == 1


def test_cancellation_closes_the_upstream_stream_when_cleanup_fails() -> None:
    """Cancellation triggers application cleanup without retrying the stream."""
    stream = FakeChatStream(
        texts=["first"],
        block_after_texts=True,
        close_error=RuntimeError("cleanup failed"),
    )
    service = ChatApplicationService(FakeChatModel(stream=stream))

    async def consume_until_cancelled() -> None:
        opened_stream = await service.open_stream("Cancellation test")
        async for _ in service.stream_text(opened_stream):
            pass

    async def cancel_consumer() -> None:
        task = asyncio.create_task(consume_until_cancelled())
        await asyncio.sleep(0)
        await asyncio.sleep(0)
        task.cancel()
        with pytest.raises(asyncio.CancelledError):
            await task

    asyncio.run(cancel_consumer())

    assert stream.closed
    assert stream.close_calls == 1
