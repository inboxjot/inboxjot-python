from typing import TYPE_CHECKING
from urllib.parse import quote

from .types import ListLogsOptions, Log, LogPage

if TYPE_CHECKING:
    from ._client import AsyncInboxjot, Inboxjot


def _log_path(request_id: str) -> str:
    return f"/v1/logs/{quote(request_id, safe='')}"


class Logs:
    def __init__(self, client: "Inboxjot") -> None:
        self._client = client

    def list(
        self,
        query: ListLogsOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> LogPage:
        return self._client.request(
            "GET",
            "/v1/logs",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def get(
        self,
        request_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> Log:
        return self._client.request(
            "GET",
            _log_path(request_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )


class AsyncLogs:
    def __init__(self, client: "AsyncInboxjot") -> None:
        self._client = client

    async def list(
        self,
        query: ListLogsOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> LogPage:
        return await self._client.request(
            "GET",
            "/v1/logs",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def get(
        self,
        request_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> Log:
        return await self._client.request(
            "GET",
            _log_path(request_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )
