"""Network-free chat model fakes for application and route tests."""

import asyncio
from collections.abc import AsyncIterator

from ai_workspace.services.chat_service import ChatModelStream, TextDelta, Usage


class FakeChatStream(ChatModelStream):
    """A controllable provider-neutral stream with explicit close evidence."""

    def __init__(
        self,
        *,
        texts: list[str],
        usage: Usage | None = None,
        error: Exception | None = None,
        block_after_texts: bool = False,
    ) -> None:
        self._texts = texts
        self._usage = usage
        self._error = error
        self._block_after_texts = block_after_texts
        self.closed = False

    @property
    def usage(self) -> Usage | None:
        return self._usage

    def __aiter__(self) -> AsyncIterator[TextDelta]:
        return self._iterate()

    async def _iterate(self) -> AsyncIterator[TextDelta]:
        for text in self._texts:
            yield TextDelta(text=text)
        if self._block_after_texts:
            await asyncio.Future[None]()
        if self._error is not None:
            raise self._error

    async def close(self) -> None:
        self.closed = True


class FakeChatModel:
    """A controllable chat-model port that never performs network I/O."""

    def __init__(
        self,
        *,
        stream: FakeChatStream | None = None,
        open_error: Exception | None = None,
    ) -> None:
        self.stream = stream or FakeChatStream(texts=[])
        self.open_error = open_error
        self.messages: list[str] = []

    async def open_stream(self, message: str) -> FakeChatStream:
        self.messages.append(message)
        if self.open_error is not None:
            raise self.open_error
        return self.stream
