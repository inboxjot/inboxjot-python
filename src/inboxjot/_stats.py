from typing import TYPE_CHECKING

from .types import GetStatsOptions, StatsReport

if TYPE_CHECKING:
    from ._client import AsyncInboxjot, Inboxjot


class Stats:
    def __init__(self, client: "Inboxjot") -> None:
        self._client = client

    def get(
        self,
        query: GetStatsOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> StatsReport:
        return self._client.request(
            "GET",
            "/v1/stats",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )


class AsyncStats:
    def __init__(self, client: "AsyncInboxjot") -> None:
        self._client = client

    async def get(
        self,
        query: GetStatsOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> StatsReport:
        return await self._client.request(
            "GET",
            "/v1/stats",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )
