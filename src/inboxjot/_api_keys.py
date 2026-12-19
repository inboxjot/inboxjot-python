from typing import TYPE_CHECKING
from urllib.parse import quote

from .types import ApiKey, ApiKeyPage, ListApiKeysOptions

if TYPE_CHECKING:
    from ._client import AsyncInboxjot, Inboxjot


def _api_key_path(key_id: str) -> str:
    return f"/v1/api-keys/{quote(key_id, safe='')}"


class ApiKeys:
    def __init__(self, client: "Inboxjot") -> None:
        self._client = client

    def list(
        self,
        query: ListApiKeysOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> ApiKeyPage:
        return self._client.request(
            "GET",
            "/v1/api-keys",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def get(
        self,
        key_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> ApiKey:
        return self._client.request(
            "GET",
            _api_key_path(key_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )


class AsyncApiKeys:
    def __init__(self, client: "AsyncInboxjot") -> None:
        self._client = client

    async def list(
        self,
        query: ListApiKeysOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> ApiKeyPage:
        return await self._client.request(
            "GET",
            "/v1/api-keys",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def get(
        self,
        key_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> ApiKey:
        return await self._client.request(
            "GET",
            _api_key_path(key_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )
