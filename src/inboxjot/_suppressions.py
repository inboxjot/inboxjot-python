from typing import TYPE_CHECKING
from urllib.parse import quote

from .types import (
    CreateSuppressionsOptions,
    CreateSuppressionsResponse,
    DeleteSuppressionResponse,
    ListSuppressionsOptions,
    SuppressionPage,
)

if TYPE_CHECKING:
    from ._client import AsyncInboxjot, Inboxjot


def _suppression_path(suppression_id: str) -> str:
    return f"/v1/suppressions/{quote(suppression_id, safe='')}"


class Suppressions:
    def __init__(self, client: "Inboxjot") -> None:
        self._client = client

    def list(
        self,
        query: ListSuppressionsOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> SuppressionPage:
        return self._client.request(
            "GET",
            "/v1/suppressions",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def create(
        self,
        suppressions: CreateSuppressionsOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> CreateSuppressionsResponse:
        return self._client.request(
            "POST",
            "/v1/suppressions",
            suppressions,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def delete(
        self,
        suppression_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> DeleteSuppressionResponse:
        return self._client.request(
            "DELETE",
            _suppression_path(suppression_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )


class AsyncSuppressions:
    def __init__(self, client: "AsyncInboxjot") -> None:
        self._client = client

    async def list(
        self,
        query: ListSuppressionsOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> SuppressionPage:
        return await self._client.request(
            "GET",
            "/v1/suppressions",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def create(
        self,
        suppressions: CreateSuppressionsOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> CreateSuppressionsResponse:
        return await self._client.request(
            "POST",
            "/v1/suppressions",
            suppressions,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def delete(
        self,
        suppression_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> DeleteSuppressionResponse:
        return await self._client.request(
            "DELETE",
            _suppression_path(suppression_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )
