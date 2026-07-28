"""Streaming chat endpoint contract."""

import json
from collections.abc import AsyncIterator
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request, status
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field, field_validator

from ai_workspace.services.chat_service import (
    ChatApplicationService,
    ChatModelConfigurationError,
    ChatModelRateLimitError,
    ChatModelRequestError,
    ChatModelStream,
    ChatModelTimeoutError,
    ChatModelUnavailableError,
    ChatModelUnexpectedError,
)

router = APIRouter()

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


def get_chat_service(request: Request) -> ChatApplicationService:
    """Retrieve the application service assembled by the app factory."""
    return request.app.state.chat_service


async def _stream_events(
    chat_service: ChatApplicationService,
    stream: ChatModelStream,
) -> AsyncIterator[str]:
    """Adapt application tokens into the SSE transport contract."""
    token_count = 0
    async for token in chat_service.stream_text(stream):
        yield _encode_sse_event("token", {"index": token_count, "text": token})
        token_count += 1
    yield _encode_sse_event("done", {"token_count": token_count})


@router.post("/chat/stream", response_class=StreamingResponse)
async def stream_chat(
    chat_request: ChatStreamRequest,
    chat_service: Annotated[ChatApplicationService, Depends(get_chat_service)],
) -> StreamingResponse:
    """Open a provider-backed SSE response for a validated message."""
    try:
        stream = await chat_service.open_stream(chat_request.message)
    except ChatModelConfigurationError as error:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Chat service configuration is unavailable.",
        ) from error
    except ChatModelTimeoutError as error:
        raise HTTPException(
            status_code=status.HTTP_504_GATEWAY_TIMEOUT,
            detail="Chat provider timed out.",
        ) from error
    except ChatModelRateLimitError as error:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Chat provider is temporarily unavailable.",
        ) from error
    except ChatModelUnavailableError as error:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Chat provider is unavailable.",
        ) from error
    except ChatModelRequestError as error:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Chat provider rejected the request.",
        ) from error
    except ChatModelUnexpectedError as error:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Chat service encountered an unexpected error.",
        ) from error

    return StreamingResponse(
        _stream_events(chat_service, stream),
        media_type="text/event-stream",
        headers=SSE_HEADERS,
    )
