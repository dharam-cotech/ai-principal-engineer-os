"""Streaming chat endpoint contract."""

import json
import logging
from collections.abc import AsyncIterator
from typing import Annotated

from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field, field_validator

from ai_workspace.services.chat_service import generate_mock_tokens

router = APIRouter()
logger = logging.getLogger(__name__)

ChatMessage = Annotated[str, Field(min_length=1, max_length=4_000)]
SSE_HEADERS = {
    "Cache-Control": "no-cache",
    "X-Accel-Buffering": "no",
}


class ChatStreamRequest(BaseModel):
    """Validated request for a single stateless chat stream."""

    message: ChatMessage

    @field_validator("message")
    @classmethod
    def require_non_blank_message(cls, value: str) -> str:
        """Normalize the message and reject whitespace-only input."""
        normalized_value = value.strip()
        if not normalized_value:
            raise ValueError("message must not be blank")
        return normalized_value


def _encode_sse_event(event: str, data: dict[str, int | str]) -> str:
    """Encode one named Server-Sent Event."""
    payload = json.dumps(data, separators=(",", ":"))
    return f"event: {event}\ndata: {payload}\n\n"


async def _stream_events(message: str) -> AsyncIterator[str]:
    """Adapt application tokens into the SSE transport contract."""
    try:
        token_count = 0
        async for token in generate_mock_tokens(message):
            yield _encode_sse_event("token", {"index": token_count, "text": token})
            token_count += 1
        yield _encode_sse_event("done", {"token_count": token_count})
    except Exception:
        logger.exception("chat stream failed")
        raise


@router.post("/chat/stream", response_class=StreamingResponse)
def stream_chat(request: ChatStreamRequest) -> StreamingResponse:
    """Open a deterministic mock-token SSE response for a validated message."""
    return StreamingResponse(
        _stream_events(request.message),
        media_type="text/event-stream",
        headers=SSE_HEADERS,
    )
