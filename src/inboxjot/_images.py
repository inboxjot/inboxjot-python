from typing import TYPE_CHECKING
from urllib.parse import quote

from .types import (
    AddImageOptions,
    CreateImageUploadUrlOptions,
    DeleteImageResponse,
    Image,
    ImageContentType,
    ImagePage,
    ImageUploadTarget,
    ListImagesOptions,
    UploadImageOptions,
)

if TYPE_CHECKING:
    from ._client import AsyncInboxjot, Inboxjot


def _image_path(image_id: str) -> str:
    return f"/v1/images/{quote(image_id, safe='')}"


def _get_content_type(file: bytes) -> ImageContentType:
    if file.startswith(b"\x89PNG\r\n\x1a\n"):
        return "image/png"
    if file.startswith(b"\xff\xd8\xff"):
        return "image/jpeg"
    if file.startswith(b"GIF8"):
        return "image/gif"

    raise ValueError("The image must be a PNG, JPEG or GIF file")


def _to_add_options(key: str, file_name: str | None) -> AddImageOptions:
    image: AddImageOptions = {"key": key}
    if file_name is not None:
        image["file_name"] = file_name

    return image


class Images:
    def __init__(self, client: "Inboxjot") -> None:
        self._client = client

    def list(
        self,
        query: ListImagesOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> ImagePage:
        return self._client.request(
            "GET",
            "/v1/images",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def upload(
        self,
        image: UploadImageOptions,
        *,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> Image:
        file = image["file"]
        content_type = _get_content_type(file)
        target = self.create_upload_url(
            {"content_type": content_type, "size": len(file)},
            timeout=timeout,
            max_retries=max_retries,
        )
        self._client.put(target["upload_url"], file, content_type, timeout=timeout)

        return self.add(
            _to_add_options(target["key"], image.get("file_name")),
            timeout=timeout,
            max_retries=max_retries,
        )

    def create_upload_url(
        self,
        upload: CreateImageUploadUrlOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> ImageUploadTarget:
        return self._client.request(
            "POST",
            "/v1/images/presign",
            upload,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def add(
        self,
        image: AddImageOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> Image:
        return self._client.request(
            "POST",
            "/v1/images",
            image,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def get(
        self,
        image_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> Image:
        return self._client.request(
            "GET",
            _image_path(image_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def delete(
        self,
        image_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> DeleteImageResponse:
        return self._client.request(
            "DELETE",
            _image_path(image_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )


class AsyncImages:
    def __init__(self, client: "AsyncInboxjot") -> None:
        self._client = client

    async def list(
        self,
        query: ListImagesOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> ImagePage:
        return await self._client.request(
            "GET",
            "/v1/images",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def upload(
        self,
        image: UploadImageOptions,
        *,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> Image:
        file = image["file"]
        content_type = _get_content_type(file)
        target = await self.create_upload_url(
            {"content_type": content_type, "size": len(file)},
            timeout=timeout,
            max_retries=max_retries,
        )
        await self._client.put(target["upload_url"], file, content_type, timeout=timeout)

        return await self.add(
            _to_add_options(target["key"], image.get("file_name")),
            timeout=timeout,
            max_retries=max_retries,
        )

    async def create_upload_url(
        self,
        upload: CreateImageUploadUrlOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> ImageUploadTarget:
        return await self._client.request(
            "POST",
            "/v1/images/presign",
            upload,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def add(
        self,
        image: AddImageOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> Image:
        return await self._client.request(
            "POST",
            "/v1/images",
            image,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def get(
        self,
        image_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> Image:
        return await self._client.request(
            "GET",
            _image_path(image_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def delete(
        self,
        image_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> DeleteImageResponse:
        return await self._client.request(
            "DELETE",
            _image_path(image_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )
