from helpers import MockApi, check_routes, json_reply

from inboxjot.types import Log, LogPage

BASE = "https://api.test/v1/logs"


def test_maps_each_method_to_its_route() -> None:
    check_routes(
        [
            (
                lambda i: i.logs.list(
                    {"outcome": "failed", "api_key_id": "api_1", "direction": "asc"}
                ),
                f"GET {BASE}?outcome=failed&api_key_id=api_1&direction=asc",
            ),
            (lambda i: i.logs.get("req 1"), f"GET {BASE}/req%201"),
        ]
    )


def test_decodes_logs() -> None:
    log: Log = {
        "request_id": "5f0c6a2e-8d1b-4c7a-9e3f-2b6d4a1c8e90",
        "method": "POST",
        "path": "/v1/emails",
        "status": 200,
        "summary": "Queued an email to riti@example.com",
        "api_key_id": "api_1",
        "occurred_at": "2026-10-15T14:02:33Z",
        "duration_ms": 84,
        "resource_id": "eml_1",
        "request_body": '{"to":"riti@example.com"}',
        "response_body": '{"id":"eml_1"}',
        "response_size": 14,
        "ip_address": "203.0.113.7",
        "api_key_name": "Production",
        "caller_kind": "key",
    }
    page: LogPage = {
        "data": [
            {
                "request_id": "5f0c6a2e-8d1b-4c7a-9e3f-2b6d4a1c8e90",
                "method": "POST",
                "path": "/v1/emails",
                "status": 422,
                "summary": "",
                "api_key_id": "api_1",
                "occurred_at": "2026-10-15T14:02:33Z",
                "duration_ms": 12,
                "error_name": "validation_error",
                "error_message": "The subject is missing.",
                "api_key_name": None,
                "caller_kind": None,
            }
        ],
        "next_cursor": "8f14e45f-ceea-467a-9575-5b9d1f6c2a10",
        "prev_cursor": None,
    }
    unknown = {**log, "caller_kind": "robot"}
    api = MockApi(json_reply(unknown), json_reply(page))
    inboxjot = api.client()

    assert inboxjot.logs.get("5f0c6a2e-8d1b-4c7a-9e3f-2b6d4a1c8e90") == unknown
    assert inboxjot.logs.list() == page
