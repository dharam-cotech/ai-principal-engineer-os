"""Tests for provider-independent chat lifecycle behaviour."""

import asyncio
import logging

import pytest

from ai_workspace.services.chat_service import ChatApplicationService, Usage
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


def test_cancellation_closes_the_upstream_stream() -> None:
    """Cancellation triggers application cleanup without retrying the stream."""
    stream = FakeChatStream(texts=["first"], block_after_texts=True)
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
