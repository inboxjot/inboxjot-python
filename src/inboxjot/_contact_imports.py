import builtins
from typing import TYPE_CHECKING
from urllib.parse import quote

from .types import (
    ContactImport,
    ContactImportUploadTarget,
    CreateContactImportOptions,
    CreateContactImportUploadUrlOptions,
)

if TYPE_CHECKING:
    from ._client import AsyncInboxjot, Inboxjot


def _import_path(import_id: str) -> str:
    return f"/v1/contact-imports/{quote(import_id, safe='')}"


class ContactImports:
    def __init__(self, client: "Inboxjot") -> None:
        self._client = client

    def list(
        self,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> builtins.list[ContactImport]:
        return self._client.request(
            "GET",
            "/v1/contact-imports",
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def create_upload_url(
        self,
        file: CreateContactImportUploadUrlOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> ContactImportUploadTarget:
        return self._client.request(
            "POST",
            "/v1/contact-imports/presign",
            file,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def create(
        self,
        contact_import: CreateContactImportOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> ContactImport:
        return self._client.request(
            "POST",
            "/v1/contact-imports",
            contact_import,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def get(
        self,
        import_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> ContactImport:
        return self._client.request(
            "GET",
            _import_path(import_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )


class AsyncContactImports:
    def __init__(self, client: "AsyncInboxjot") -> None:
        self._client = client

    async def list(
        self,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> builtins.list[ContactImport]:
        return await self._client.request(
            "GET",
            "/v1/contact-imports",
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def create_upload_url(
        self,
        file: CreateContactImportUploadUrlOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> ContactImportUploadTarget:
        return await self._client.request(
            "POST",
            "/v1/contact-imports/presign",
            file,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def create(
        self,
        contact_import: CreateContactImportOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> ContactImport:
        return await self._client.request(
            "POST",
            "/v1/contact-imports",
            contact_import,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def get(
        self,
        import_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> ContactImport:
        return await self._client.request(
            "GET",
            _import_path(import_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )
