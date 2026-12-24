from typing import TYPE_CHECKING
from urllib.parse import quote

from .types import (
    BlockedPattern,
    BlockedPatternPage,
    CreateBlockedPatternOptions,
    DeleteBlockedPatternResponse,
    ListBlockedPatternsOptions,
    UpdateBlockedPatternOptions,
)

if TYPE_CHECKING:
    from ._client import AsyncInboxjot, Inboxjot


def _blocked_pattern_path(blocked_pattern_id: str) -> str:
    return f"/v1/blocked-patterns/{quote(blocked_pattern_id, safe='')}"


class BlockedPatterns:
    def __init__(self, client: "Inboxjot") -> None:
        self._client = client

    def list(
        self,
        query: ListBlockedPatternsOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> BlockedPatternPage:
        return self._client.request(
            "GET",
            "/v1/blocked-patterns",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def create(
        self,
        pattern: CreateBlockedPatternOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> BlockedPattern:
        return self._client.request(
            "POST",
            "/v1/blocked-patterns",
            pattern,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def update(
        self,
        blocked_pattern_id: str,
        pattern: UpdateBlockedPatternOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> BlockedPattern:
        return self._client.request(
            "PATCH",
            _blocked_pattern_path(blocked_pattern_id),
            pattern,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def delete(
        self,
        blocked_pattern_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> DeleteBlockedPatternResponse:
        return self._client.request(
            "DELETE",
            _blocked_pattern_path(blocked_pattern_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )


class AsyncBlockedPatterns:
    def __init__(self, client: "AsyncInboxjot") -> None:
        self._client = client

    async def list(
        self,
        query: ListBlockedPatternsOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> BlockedPatternPage:
        return await self._client.request(
            "GET",
            "/v1/blocked-patterns",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def create(
        self,
        pattern: CreateBlockedPatternOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> BlockedPattern:
        return await self._client.request(
            "POST",
            "/v1/blocked-patterns",
            pattern,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def update(
        self,
        blocked_pattern_id: str,
        pattern: UpdateBlockedPatternOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> BlockedPattern:
        return await self._client.request(
            "PATCH",
            _blocked_pattern_path(blocked_pattern_id),
            pattern,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def delete(
        self,
        blocked_pattern_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> DeleteBlockedPatternResponse:
        return await self._client.request(
            "DELETE",
            _blocked_pattern_path(blocked_pattern_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )
