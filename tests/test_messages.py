import asyncio

import httpx
import pytest
from helpers import MockApi, api_error, check_routes, json_reply, read_body

from inboxjot import Inboxjot, InboxjotError
from inboxjot.types import InboundMessageDetail, InboundNote

BASE = "https://api.test/v1/messages"
LINK = "https://files.test/msg_1.eml?sig=abc"


def redirect(location: str = LINK) -> httpx.Response:
    return httpx.Response(302, headers={"location": location})


def test_maps_each_method_to_its_route() -> None:
    check_routes(
        [
            (
                lambda i: i.messages.list({"status": "held,failed", "tag": "billing"}),
                f"GET {BASE}?status=held%2Cfailed&tag=billing",
            ),
            (lambda i: i.messages.get("msg_1"), f"GET {BASE}/msg_1"),
            (lambda i: i.messages.update("msg_1", {"add_tags": ["vip"]}), f"PATCH {BASE}/msg_1"),
            (lambda i: i.messages.release("msg_1"), f"POST {BASE}/msg_1/release"),
            (
                lambda i: i.messages.reply("msg_1", {"from": "hi@acme.dev", "text": "Thanks"}),
                f"POST {BASE}/msg_1/reply",
            ),
            (lambda i: i.messages.timeline("msg_1"), f"GET {BASE}/msg_1/timeline"),
            (lambda i: i.messages.tags({"search": "bil"}), f"GET {BASE}/tags?search=bil"),
            (lambda i: i.messages.notes.list("msg_1"), f"GET {BASE}/msg_1/notes"),
            (
                lambda i: i.messages.notes.create("msg_1", {"body": "Called her"}),
                f"POST {BASE}/msg_1/notes",
            ),
            (
                lambda i: i.messages.notes.update("msg_1", "note_1", {"body": "Done"}),
                f"PATCH {BASE}/msg_1/notes/note_1",
            ),
            (
                lambda i: i.messages.notes.delete("msg_1", "note_1"),
                f"DELETE {BASE}/msg_1/notes/note_1",
            ),
        ]
    )


def test_sends_the_reply_body() -> None:
    api = MockApi(json_reply({"id": "eml_1"}, 202))

    result = api.client().messages.reply(
        "msg_1", {"from": "hi@acme.dev", "html": "<p>Hi</p>", "reply_all": True}
    )

    assert result == {"id": "eml_1"}
    assert read_body(api.requests[0]) == {
        "from": "hi@acme.dev",
        "html": "<p>Hi</p>",
        "reply_all": True,
    }


def test_returns_the_link_of_the_raw_message_and_attachment() -> None:
    api = MockApi(redirect(), redirect("https://files.test/photo.jpg"))
    inboxjot = api.client()

    assert inboxjot.messages.raw("msg_1") == LINK
    assert inboxjot.messages.attachment("msg_1", "att 1") == "https://files.test/photo.jpg"
    assert api.routes() == [
        f"GET {BASE}/msg_1/raw",
        f"GET {BASE}/msg_1/attachments/att%201",
    ]


def test_does_not_follow_the_link_when_the_client_follows_redirects() -> None:
    api = MockApi(redirect())
    http_client = httpx.Client(transport=httpx.MockTransport(api.handle), follow_redirects=True)
    inboxjot = Inboxjot(api_key="ibx_test", base_url="https://api.test", http_client=http_client)

    assert inboxjot.messages.raw("msg_1") == LINK
    assert len(api.requests) == 1


def test_raises_the_api_error_of_a_blocked_attachment() -> None:
    api = MockApi(api_error(403, "forbidden"))

    with pytest.raises(InboxjotError) as raised:
        api.client().messages.attachment("msg_1", "att_1")

    assert raised.value.status == 403


def test_treats_a_redirect_from_a_json_route_as_an_error() -> None:
    api = MockApi(redirect())

    with pytest.raises(InboxjotError) as raised:
        api.client().messages.get("msg_1")

    assert raised.value.status == 302


def test_async_client_returns_the_link() -> None:
    api = MockApi(redirect(), redirect())

    async def run() -> None:
        async with api.async_client() as inboxjot:
            assert await inboxjot.messages.raw("msg_1") == LINK
            assert await inboxjot.messages.attachment("msg_1", "att_1") == LINK

    asyncio.run(run())

    assert api.routes() == [f"GET {BASE}/msg_1/raw", f"GET {BASE}/msg_1/attachments/att_1"]


def test_decodes_messages_and_notes() -> None:
    message: InboundMessageDetail = {
        "id": "msg_1",
        "inbox_id": "inb_1",
        "inbox_name": "Support",
        "recipient": "support@inbound.acme.dev",
        "from": {"email": "riti@example.com", "name": "Riti Shah"},
        "subject": "Order 4821 arrived damaged",
        "preview": "Hi, the box was crushed.",
        "status": "delivered",
        "status_reason": None,
        "tags": ["billing"],
        "thread_id": "thr_1",
        "attachment_count": 1,
        "size": 48213,
        "received_at": "2026-11-20T09:14:02Z",
        "to": ["support@inbound.acme.dev"],
        "cc": [],
        "reply_to": [],
        "message_id": "<CAF4mN2x7Qp@mail.example.com>",
        "in_reply_to": None,
        "references": [],
        "text": "Hi, the box was crushed.",
        "html": None,
        "reply_text": "Hi, the box was crushed.",
        "headers": [{"name": "Subject", "value": "Order 4821 arrived damaged"}],
        "authentication": {"spf": "pass", "dkim": "pass", "dmarc": "pass"},
        "spam": "pass",
        "virus": "pass",
        "attachments": [
            {
                "id": "att_1",
                "filename": "photo.jpg",
                "content_type": "image/jpeg",
                "size": 41820,
                "content_id": None,
                "disposition": "attachment",
                "blocked": False,
            }
        ],
        "deliveries": [],
        "forward": None,
        "previous_id": None,
        "next_id": None,
    }
    note: InboundNote = {
        "id": "note_1",
        "body": "Called her",
        "author": None,
        "api_key": {"id": "key_1", "name": "Helpdesk"},
        "created_at": "2026-11-20T10:00:00Z",
        "updated_at": "2026-11-20T10:00:00Z",
    }
    unknown = {**message, "status": "archived"}
    api = MockApi(json_reply(unknown), json_reply(note, 201))
    inboxjot = api.client()

    assert inboxjot.messages.get("msg_1") == unknown
    assert inboxjot.messages.notes.create("msg_1", {"body": "Called her"}) == note
