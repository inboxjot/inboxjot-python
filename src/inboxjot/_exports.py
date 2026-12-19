import builtins
from typing import TYPE_CHECKING
from urllib.parse import quote

from .types import CreateExportOptions, Export

if TYPE_CHECKING:
    from ._client import AsyncInboxjot, Inboxjot


def _export_path(export_id: str) -> str:
    return f"/v1/exports/{quote(export_id, safe='')}"


class Exports:
    def __init__(self, client: "Inboxjot") -> None:
        self._client = client

    def list(
        self,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> builtins.list[Export]:
        return self._client.request(
            "GET",
            "/v1/exports",
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def create(
        self,
        export: CreateExportOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> Export:
        return self._client.request(
            "POST",
            "/v1/exports",
            export,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def get(
        self,
        export_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> Export:
        return self._client.request(
            "GET",
            _export_path(export_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )


class AsyncExports:
    def __init__(self, client: "AsyncInboxjot") -> None:
        self._client = client

    async def list(
        self,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> builtins.list[Export]:
        return await self._client.request(
            "GET",
            "/v1/exports",
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def create(
        self,
        export: CreateExportOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> Export:
        return await self._client.request(
            "POST",
            "/v1/exports",
            export,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def get(
        self,
        export_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> Export:
        return await self._client.request(
            "GET",
            _export_path(export_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )
