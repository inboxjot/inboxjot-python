import builtins
from typing import TYPE_CHECKING

from .types import ContactProperty

if TYPE_CHECKING:
    from ._client import AsyncInboxjot, Inboxjot


class ContactProperties:
    def __init__(self, client: "Inboxjot") -> None:
        self._client = client

    def list(
        self,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> builtins.list[ContactProperty]:
        return self._client.request(
            "GET",
            "/v1/contact-properties",
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )


class AsyncContactProperties:
    def __init__(self, client: "AsyncInboxjot") -> None:
        self._client = client

    async def list(
        self,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> builtins.list[ContactProperty]:
        return await self._client.request(
            "GET",
            "/v1/contact-properties",
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )
