from typing import TYPE_CHECKING
from urllib.parse import quote

from .types import (
    CreateInboxOptions,
    DeleteInboxResponse,
    InboundStatsOptions,
    InboundStatsReport,
    Inbox,
    InboxPage,
    ListInboxesOptions,
    SendInboxTestResponse,
    UpdateInboxOptions,
)

if TYPE_CHECKING:
    from ._client import AsyncInboxjot, Inboxjot


def _inbox_path(inbox_id: str) -> str:
    return f"/v1/inboxes/{quote(inbox_id, safe='')}"


class Inboxes:
    def __init__(self, client: "Inboxjot") -> None:
        self._client = client

    def list(
        self,
        query: ListInboxesOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboxPage:
        return self._client.request(
            "GET",
            "/v1/inboxes",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def create(
        self,
        inbox: CreateInboxOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> Inbox:
        return self._client.request(
            "POST",
            "/v1/inboxes",
            inbox,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def get(
        self,
        inbox_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> Inbox:
        return self._client.request(
            "GET",
            _inbox_path(inbox_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def update(
        self,
        inbox_id: str,
        inbox: UpdateInboxOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> Inbox:
        return self._client.request(
            "PATCH",
            _inbox_path(inbox_id),
            inbox,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def delete(
        self,
        inbox_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> DeleteInboxResponse:
        return self._client.request(
            "DELETE",
            _inbox_path(inbox_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def send_test(
        self,
        inbox_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> SendInboxTestResponse:
        return self._client.request(
            "POST",
            f"{_inbox_path(inbox_id)}/test",
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def resend_forwarding_link(
        self,
        inbox_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> Inbox:
        return self._client.request(
            "POST",
            f"{_inbox_path(inbox_id)}/forwarding/resend",
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def stats(
        self,
        query: InboundStatsOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundStatsReport:
        return self._client.request(
            "GET",
            "/v1/inbound/stats",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )


class AsyncInboxes:
    def __init__(self, client: "AsyncInboxjot") -> None:
        self._client = client

    async def list(
        self,
        query: ListInboxesOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboxPage:
        return await self._client.request(
            "GET",
            "/v1/inboxes",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def create(
        self,
        inbox: CreateInboxOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> Inbox:
        return await self._client.request(
            "POST",
            "/v1/inboxes",
            inbox,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def get(
        self,
        inbox_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> Inbox:
        return await self._client.request(
            "GET",
            _inbox_path(inbox_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def update(
        self,
        inbox_id: str,
        inbox: UpdateInboxOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> Inbox:
        return await self._client.request(
            "PATCH",
            _inbox_path(inbox_id),
            inbox,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def delete(
        self,
        inbox_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> DeleteInboxResponse:
        return await self._client.request(
            "DELETE",
            _inbox_path(inbox_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def send_test(
        self,
        inbox_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> SendInboxTestResponse:
        return await self._client.request(
            "POST",
            f"{_inbox_path(inbox_id)}/test",
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def resend_forwarding_link(
        self,
        inbox_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> Inbox:
        return await self._client.request(
            "POST",
            f"{_inbox_path(inbox_id)}/forwarding/resend",
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def stats(
        self,
        query: InboundStatsOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundStatsReport:
        return await self._client.request(
            "GET",
            "/v1/inbound/stats",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )
