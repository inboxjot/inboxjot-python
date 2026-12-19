from helpers import MockApi, check_routes, json_reply

from inboxjot.types import WebhookDeliveryDetail, WebhookDeliveryPage

BASE = "https://api.test/v1/webhook-deliveries"


def test_maps_each_method_to_its_route() -> None:
    check_routes(
        [
            (
                lambda i: i.webhook_deliveries.list(
                    {"endpoint_id": "whk_1", "event_type": "email.bounced", "outcome": "failed"}
                ),
                f"GET {BASE}?endpoint_id=whk_1&event_type=email.bounced&outcome=failed",
            ),
            (lambda i: i.webhook_deliveries.get("whd_1"), f"GET {BASE}/whd_1"),
            (lambda i: i.webhook_deliveries.replay("whd_1"), f"POST {BASE}/whd_1/replay"),
        ]
    )


def test_replays_with_the_idempotency_key() -> None:
    api = MockApi(json_reply({"delivery_id": "whd_2"}))

    result = api.client().webhook_deliveries.replay("whd_1", idempotency_key="key_1")

    request = api.requests[0]
    assert result == {"delivery_id": "whd_2"}
    assert request.content == b""
    assert request.headers["Idempotency-Key"] == "key_1"


def test_decodes_webhook_deliveries() -> None:
    delivery: WebhookDeliveryDetail = {
        "delivery_id": "whd_1",
        "event_id": "evt_1",
        "event_type": "email.delivered",
        "email_id": "eml_1",
        "endpoint_id": "whk_1",
        "endpoint_name": "Production",
        "endpoint_url": None,
        "payload": '{"id":"evt_1","type":"email.delivered"}',
        "created_at": "2026-10-21T11:40:02Z",
        "next_attempt_at": None,
        "headers": {
            "Content-Type": "application/json",
            "User-Agent": "Inboxjot-Webhooks/1.0",
            "webhook-id": "evt_1",
            "webhook-timestamp": "1792582928",
            "webhook-signature": "v1,K5oZfzN95Z9UVu1EsfQmfVNQhnkZ2pj9o9NDN/H/pI4=",
        },
        "attempts": [
            {
                "attempt": 1,
                "status": 503,
                "duration_ms": 410,
                "error": "Service Unavailable",
                "response_body": "unavailable",
                "attempted_at": "2026-10-21T11:40:02Z",
            }
        ],
    }
    page: WebhookDeliveryPage = {
        "data": [
            {
                "delivery_id": "whd_1",
                "event_id": "evt_1",
                "event_type": "email.delivered",
                "endpoint_id": "whk_1",
                "email_id": "eml_1",
                "status": 200,
                "attempt": 1,
                "duration_ms": 81,
                "created_at": "2026-10-21T11:42:08Z",
                "last_attempt_at": "2026-10-21T11:42:08Z",
                "next_attempt_at": None,
                "endpoint_name": None,
            }
        ],
        "next_cursor": None,
        "prev_cursor": None,
    }
    api = MockApi(json_reply(delivery), json_reply(page))
    inboxjot = api.client()

    assert inboxjot.webhook_deliveries.get("whd_1") == delivery
    assert inboxjot.webhook_deliveries.list() == page
