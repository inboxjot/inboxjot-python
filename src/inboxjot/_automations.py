from typing import TYPE_CHECKING
from urllib.parse import quote

from .types import (
    AutomationDetail,
    AutomationPage,
    CreateAutomationOptions,
    DeleteAutomationResponse,
    ListAutomationsOptions,
    UpdateAutomationOptions,
    UpdateAutomationStatusOptions,
)

if TYPE_CHECKING:
    from ._client import AsyncInboxjot, Inboxjot


def _automation_path(automation_id: str) -> str:
    return f"/v1/automations/{quote(automation_id, safe='')}"


class Automations:
    def __init__(self, client: "Inboxjot") -> None:
        self._client = client

    def list(
        self,
        query: ListAutomationsOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> AutomationPage:
        return self._client.request(
            "GET",
            "/v1/automations",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def create(
        self,
        automation: CreateAutomationOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> AutomationDetail:
        return self._client.request(
            "POST",
            "/v1/automations",
            automation,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def get(
        self,
        automation_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> AutomationDetail:
        return self._client.request(
            "GET",
            _automation_path(automation_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def update(
        self,
        automation_id: str,
        automation: UpdateAutomationOptions,
        *,
        idempotency_key: str | None = None,
        if_match: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> AutomationDetail:
        return self._client.request(
            "PATCH",
            _automation_path(automation_id),
            automation,
            idempotency_key=idempotency_key,
            if_match=if_match,
            timeout=timeout,
            max_retries=max_retries,
        )

    def delete(
        self,
        automation_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> DeleteAutomationResponse:
        return self._client.request(
            "DELETE",
            _automation_path(automation_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def update_status(
        self,
        automation_id: str,
        status: UpdateAutomationStatusOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> AutomationDetail:
        return self._client.request(
            "POST",
            f"{_automation_path(automation_id)}/status",
            status,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )


class AsyncAutomations:
    def __init__(self, client: "AsyncInboxjot") -> None:
        self._client = client

    async def list(
        self,
        query: ListAutomationsOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> AutomationPage:
        return await self._client.request(
            "GET",
            "/v1/automations",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def create(
        self,
        automation: CreateAutomationOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> AutomationDetail:
        return await self._client.request(
            "POST",
            "/v1/automations",
            automation,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def get(
        self,
        automation_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> AutomationDetail:
        return await self._client.request(
            "GET",
            _automation_path(automation_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def update(
        self,
        automation_id: str,
        automation: UpdateAutomationOptions,
        *,
        idempotency_key: str | None = None,
        if_match: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> AutomationDetail:
        return await self._client.request(
            "PATCH",
            _automation_path(automation_id),
            automation,
            idempotency_key=idempotency_key,
            if_match=if_match,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def delete(
        self,
        automation_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> DeleteAutomationResponse:
        return await self._client.request(
            "DELETE",
            _automation_path(automation_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def update_status(
        self,
        automation_id: str,
        status: UpdateAutomationStatusOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> AutomationDetail:
        return await self._client.request(
            "POST",
            f"{_automation_path(automation_id)}/status",
            status,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )
