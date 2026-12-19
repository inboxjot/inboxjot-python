from typing import TYPE_CHECKING
from urllib.parse import quote

from .types import InboundThreadDetail, InboundThreadPage, ListThreadsOptions

if TYPE_CHECKING:
    from ._client import AsyncInboxjot, Inboxjot


def _thread_path(thread_id: str) -> str:
    return f"/v1/threads/{quote(thread_id, safe='')}"


class Threads:
    def __init__(self, client: "Inboxjot") -> None:
        self._client = client

    def list(
        self,
        query: ListThreadsOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundThreadPage:
        return self._client.request(
            "GET",
            "/v1/threads",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def get(
        self,
        thread_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundThreadDetail:
        return self._client.request(
            "GET",
            _thread_path(thread_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )


class AsyncThreads:
    def __init__(self, client: "AsyncInboxjot") -> None:
        self._client = client

    async def list(
        self,
        query: ListThreadsOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundThreadPage:
        return await self._client.request(
            "GET",
            "/v1/threads",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def get(
        self,
        thread_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundThreadDetail:
        return await self._client.request(
            "GET",
            _thread_path(thread_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )
