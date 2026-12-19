from typing import TYPE_CHECKING
from urllib.parse import quote

from .types import (
    ListWebhookDeliveriesOptions,
    ReplayWebhookDeliveryResponse,
    WebhookDeliveryDetail,
    WebhookDeliveryPage,
)

if TYPE_CHECKING:
    from ._client import AsyncInboxjot, Inboxjot


def _delivery_path(delivery_id: str) -> str:
    return f"/v1/webhook-deliveries/{quote(delivery_id, safe='')}"


class WebhookDeliveries:
    def __init__(self, client: "Inboxjot") -> None:
        self._client = client

    def list(
        self,
        query: ListWebhookDeliveriesOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> WebhookDeliveryPage:
        return self._client.request(
            "GET",
            "/v1/webhook-deliveries",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def get(
        self,
        delivery_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> WebhookDeliveryDetail:
        return self._client.request(
            "GET",
            _delivery_path(delivery_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def replay(
        self,
        delivery_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> ReplayWebhookDeliveryResponse:
        return self._client.request(
            "POST",
            f"{_delivery_path(delivery_id)}/replay",
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )


class AsyncWebhookDeliveries:
    def __init__(self, client: "AsyncInboxjot") -> None:
        self._client = client

    async def list(
        self,
        query: ListWebhookDeliveriesOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> WebhookDeliveryPage:
        return await self._client.request(
            "GET",
            "/v1/webhook-deliveries",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def get(
        self,
        delivery_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> WebhookDeliveryDetail:
        return await self._client.request(
            "GET",
            _delivery_path(delivery_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def replay(
        self,
        delivery_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> ReplayWebhookDeliveryResponse:
        return await self._client.request(
            "POST",
            f"{_delivery_path(delivery_id)}/replay",
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )
