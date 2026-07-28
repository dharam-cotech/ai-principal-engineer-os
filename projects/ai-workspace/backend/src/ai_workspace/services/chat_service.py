"""Deterministic mock chat behaviour without HTTP dependencies."""

from collections.abc import AsyncIterator


async def generate_mock_tokens(message: str) -> AsyncIterator[str]:
    """Yield a deterministic response token sequence for a validated message."""
    for token in ("Mock ", "response ", "for: ", message):
        yield token
