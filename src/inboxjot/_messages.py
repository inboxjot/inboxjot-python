from typing import TYPE_CHECKING
from urllib.parse import quote

from .types import (
    CreateNoteOptions,
    DeleteNoteResponse,
    DownloadLink,
    InboundMessageDetail,
    InboundMessagePage,
    InboundNote,
    InboundNotePage,
    InboundTagList,
    InboundThreadTimeline,
    ListMessagesOptions,
    ListMessageTagsOptions,
    ListNotesOptions,
    ReplyMessageOptions,
    ReplyMessageResponse,
    UpdateMessageOptions,
    UpdateNoteOptions,
)

if TYPE_CHECKING:
    from ._client import AsyncInboxjot, Inboxjot


def _message_path(message_id: str) -> str:
    return f"/v1/messages/{quote(message_id, safe='')}"


def _attachment_path(message_id: str, attachment_id: str) -> str:
    return f"{_message_path(message_id)}/attachments/{quote(attachment_id, safe='')}"


def _notes_path(message_id: str) -> str:
    return f"{_message_path(message_id)}/notes"


def _note_path(message_id: str, note_id: str) -> str:
    return f"{_notes_path(message_id)}/{quote(note_id, safe='')}"


class MessageNotes:
    def __init__(self, client: "Inboxjot") -> None:
        self._client = client

    def list(
        self,
        message_id: str,
        query: ListNotesOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundNotePage:
        return self._client.request(
            "GET",
            _notes_path(message_id),
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def create(
        self,
        message_id: str,
        note: CreateNoteOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundNote:
        return self._client.request(
            "POST",
            _notes_path(message_id),
            note,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def update(
        self,
        message_id: str,
        note_id: str,
        note: UpdateNoteOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundNote:
        return self._client.request(
            "PATCH",
            _note_path(message_id, note_id),
            note,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def delete(
        self,
        message_id: str,
        note_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> DeleteNoteResponse:
        return self._client.request(
            "DELETE",
            _note_path(message_id, note_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )


class AsyncMessageNotes:
    def __init__(self, client: "AsyncInboxjot") -> None:
        self._client = client

    async def list(
        self,
        message_id: str,
        query: ListNotesOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundNotePage:
        return await self._client.request(
            "GET",
            _notes_path(message_id),
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def create(
        self,
        message_id: str,
        note: CreateNoteOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundNote:
        return await self._client.request(
            "POST",
            _notes_path(message_id),
            note,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def update(
        self,
        message_id: str,
        note_id: str,
        note: UpdateNoteOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundNote:
        return await self._client.request(
            "PATCH",
            _note_path(message_id, note_id),
            note,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def delete(
        self,
        message_id: str,
        note_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> DeleteNoteResponse:
        return await self._client.request(
            "DELETE",
            _note_path(message_id, note_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )


class Messages:
    def __init__(self, client: "Inboxjot") -> None:
        self._client = client
        self.notes = MessageNotes(client)

    def list(
        self,
        query: ListMessagesOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundMessagePage:
        return self._client.request(
            "GET",
            "/v1/messages",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def get(
        self,
        message_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundMessageDetail:
        return self._client.request(
            "GET",
            _message_path(message_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def update(
        self,
        message_id: str,
        message: UpdateMessageOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundMessageDetail:
        return self._client.request(
            "PATCH",
            _message_path(message_id),
            message,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def release(
        self,
        message_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundMessageDetail:
        return self._client.request(
            "POST",
            f"{_message_path(message_id)}/release",
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def retry(
        self,
        message_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundMessageDetail:
        return self._client.request(
            "POST",
            f"{_message_path(message_id)}/retry",
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def reply(
        self,
        message_id: str,
        reply: ReplyMessageOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> ReplyMessageResponse:
        return self._client.request(
            "POST",
            f"{_message_path(message_id)}/reply",
            reply,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def timeline(
        self,
        message_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundThreadTimeline:
        return self._client.request(
            "GET",
            f"{_message_path(message_id)}/timeline",
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def tags(
        self,
        query: ListMessageTagsOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundTagList:
        return self._client.request(
            "GET",
            "/v1/messages/tags",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def raw(
        self,
        message_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> DownloadLink:
        return self._client.request(
            "GET",
            f"{_message_path(message_id)}/raw",
            redirect=True,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    def attachment(
        self,
        message_id: str,
        attachment_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> DownloadLink:
        return self._client.request(
            "GET",
            _attachment_path(message_id, attachment_id),
            redirect=True,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )


class AsyncMessages:
    def __init__(self, client: "AsyncInboxjot") -> None:
        self._client = client
        self.notes = AsyncMessageNotes(client)

    async def list(
        self,
        query: ListMessagesOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundMessagePage:
        return await self._client.request(
            "GET",
            "/v1/messages",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def get(
        self,
        message_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundMessageDetail:
        return await self._client.request(
            "GET",
            _message_path(message_id),
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def update(
        self,
        message_id: str,
        message: UpdateMessageOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundMessageDetail:
        return await self._client.request(
            "PATCH",
            _message_path(message_id),
            message,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def release(
        self,
        message_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundMessageDetail:
        return await self._client.request(
            "POST",
            f"{_message_path(message_id)}/release",
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def retry(
        self,
        message_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundMessageDetail:
        return await self._client.request(
            "POST",
            f"{_message_path(message_id)}/retry",
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def reply(
        self,
        message_id: str,
        reply: ReplyMessageOptions,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> ReplyMessageResponse:
        return await self._client.request(
            "POST",
            f"{_message_path(message_id)}/reply",
            reply,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def timeline(
        self,
        message_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundThreadTimeline:
        return await self._client.request(
            "GET",
            f"{_message_path(message_id)}/timeline",
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def tags(
        self,
        query: ListMessageTagsOptions | None = None,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> InboundTagList:
        return await self._client.request(
            "GET",
            "/v1/messages/tags",
            params=query,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def raw(
        self,
        message_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> DownloadLink:
        return await self._client.request(
            "GET",
            f"{_message_path(message_id)}/raw",
            redirect=True,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def attachment(
        self,
        message_id: str,
        attachment_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
    ) -> DownloadLink:
        return await self._client.request(
            "GET",
            _attachment_path(message_id, attachment_id),
            redirect=True,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )
