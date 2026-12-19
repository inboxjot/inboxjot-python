from helpers import MockApi, check_routes, json_reply

from inboxjot.types import InboundThreadDetail, InboundThreadPage

BASE = "https://api.test/v1/threads"


def test_maps_each_method_to_its_route() -> None:
    check_routes(
        [
            (
                lambda i: i.threads.list({"inbox_id": "inb_1", "per_page": 10}),
                f"GET {BASE}?inbox_id=inb_1&per_page=10",
            ),
            (lambda i: i.threads.get("thr_1"), f"GET {BASE}/thr_1"),
        ]
    )


def test_decodes_threads() -> None:
    thread: InboundThreadDetail = {
        "id": "thr_1",
        "inbox_id": None,
        "subject": "Can I change my plan?",
        "message_count": 2,
        "last_message_at": "2026-11-20T11:51:30Z",
        "created_at": "2026-11-20T11:40:02Z",
        "messages": [
            {
                "kind": "received",
                "id": "msg_1",
                "from": {"email": "riti@example.com", "name": "Riti"},
                "to": ["support@inbound.acme.dev"],
                "subject": "Can I change my plan?",
                "text": "Hi! Can I move from yearly to monthly?",
                "status": "delivered",
                "at": "2026-11-20T11:40:02Z",
            },
            {
                "kind": "sent",
                "id": "eml_1",
                "from": {"email": "support@inbound.acme.dev", "name": None},
                "to": ["riti@example.com"],
                "subject": "Re: Can I change my plan?",
                "text": None,
                "status": "delivered",
                "at": "2026-11-20T11:51:30Z",
            },
        ],
    }
    page: InboundThreadPage = {
        "data": [
            {
                "id": "thr_1",
                "inbox_id": "inb_1",
                "subject": "Can I change my plan?",
                "message_count": 2,
                "last_message_at": "2026-11-20T11:51:30Z",
                "created_at": "2026-11-20T11:40:02Z",
            }
        ],
        "total": 1,
        "next_cursor": None,
        "prev_cursor": None,
    }
    api = MockApi(json_reply(thread), json_reply(page))
    inboxjot = api.client()

    assert inboxjot.threads.get("thr_1") == thread
    assert inboxjot.threads.list() == page
