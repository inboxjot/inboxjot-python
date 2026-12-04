from helpers import MockApi, check_routes, json_reply, read_body

from inboxjot.types import CreateInboxOptions, Inbox, InboxPage

BASE = "https://api.test/v1/inboxes"


def test_maps_each_method_to_its_route() -> None:
    check_routes(
        [
            (
                lambda i: i.inboxes.list({"search": "sup", "after": "inb_0"}),
                f"GET {BASE}?search=sup&after=inb_0",
            ),
            (
                lambda i: i.inboxes.create(
                    {"name": "Support", "local_part": "support", "destination": "api"}
                ),
                f"POST {BASE}",
            ),
            (lambda i: i.inboxes.get("inb_1"), f"GET {BASE}/inb_1"),
            (lambda i: i.inboxes.update("inb_1", {"paused": True}), f"PATCH {BASE}/inb_1"),
            (lambda i: i.inboxes.delete("inb_1"), f"DELETE {BASE}/inb_1"),
            (lambda i: i.inboxes.send_test("inb_1"), f"POST {BASE}/inb_1/test"),
            (
                lambda i: i.inboxes.resend_forwarding_link("inb_1"),
                f"POST {BASE}/inb_1/forwarding/resend",
            ),
            (
                lambda i: i.inboxes.stats(
                    {"from": "2026-11-01", "to": "2026-11-30", "tz": "Asia/Dhaka", "compare": True}
                ),
                "GET https://api.test/v1/inbound/stats"
                "?from=2026-11-01&to=2026-11-30&tz=Asia%2FDhaka&compare=true",
            ),
        ]
    )


def test_sends_the_inbox_body_and_idempotency_key() -> None:
    api = MockApi(json_reply({}, 201))
    inbox: CreateInboxOptions = {
        "name": "Hooks",
        "local_part": "hooks",
        "domain_id": "dom_1",
        "destination": "webhook",
        "webhook_endpoint_id": "whk_1",
    }

    api.client().inboxes.create(inbox, idempotency_key="key-1")

    request = api.requests[0]
    assert request.headers["Idempotency-Key"] == "key-1"
    assert read_body(request) == inbox


def test_decodes_inboxes() -> None:
    inbox: Inbox = {
        "id": "inb_1",
        "name": "Support",
        "local_part": "support",
        "domain_id": "dom_1",
        "address": "support@inbound.acme.dev",
        "host": "inbound.acme.dev",
        "destination": "forward",
        "webhook_endpoint": None,
        "forward_to": "team@acme.dev",
        "forward_status": "awaiting_approval",
        "forward_approver": {"id": "usr_1", "name": "Riti Shah"},
        "status": "pending",
        "paused_at": None,
        "paused_by": None,
        "stats": {
            "received": 3,
            "failed": 0,
            "held": 1,
            "last_message_at": "2026-11-20T09:14:02Z",
            "received_last_day": 1,
            "delivered_last_day": 1,
            "spam_last_day": 0,
            "avg_delivery_ms": None,
        },
        "created_at": "2026-11-20T09:00:00Z",
        "updated_at": "2026-11-20T09:00:00Z",
    }
    page: InboxPage = {"data": [inbox], "total": 1, "next_cursor": None, "prev_cursor": None}
    unknown = {**inbox, "status": "archived"}
    api = MockApi(json_reply(unknown), json_reply(page))
    inboxjot = api.client()

    assert inboxjot.inboxes.get("inb_1") == unknown
    assert inboxjot.inboxes.list() == page
