from helpers import MockApi, check_routes, json_reply, read_body

from inboxjot.types import (
    ApiKey,
    ApiKeyPage,
    CreateApiKeyOptions,
    CreateApiKeyResponse,
    RollApiKeyResponse,
)

BASE = "https://api.test/v1/api-keys"


def test_maps_each_method_to_its_route() -> None:
    check_routes(
        [
            (
                lambda i: i.api_keys.list({"query": "prod", "per_page": 10}),
                f"GET {BASE}?query=prod&per_page=10",
            ),
            (lambda i: i.api_keys.create({"name": "Production"}), f"POST {BASE}"),
            (lambda i: i.api_keys.get("api_1"), f"GET {BASE}/api_1"),
            (lambda i: i.api_keys.roll("api_1"), f"POST {BASE}/api_1/roll"),
            (lambda i: i.api_keys.delete("api_1"), f"DELETE {BASE}/api_1"),
        ]
    )


def test_decodes_api_keys() -> None:
    key: ApiKey = {
        "id": "api_1",
        "name": "Production",
        "prefix": "ibx",
        "short_token": "Q2pX7aN4",
        "created_at": "2026-10-21T09:00:00Z",
        "last_used_at": "2026-10-21T11:42:08Z",
        "status": "active",
        "permission": "full",
        "scopes": [],
        "domain_id": None,
        "ip_allowlist": [],
        "allowed_events": [],
        "expires_at": None,
        "creator_name": "Suhasinee Phan",
        "previous_short_token": None,
        "previous_expires_at": None,
        "domain_name": None,
        "sent_last_30_days": 1204,
        "delivered_last_30_days": 1196,
        "bounced_last_30_days": 3,
        "requests_last_30_days": 1310,
        "errors_last_30_days": 4,
        "requests_per_second": 10,
        "recent_emails": [
            {
                "id": "eml_1",
                "to": ["suhasinee@example.com"],
                "subject": "Your receipt",
                "status": "delivered",
                "created_at": "2026-10-21T11:42:08Z",
            }
        ],
        "recent_requests": [
            {
                "request_id": "5f0c6a2e-8d1b-4c7a-9e3f-2b6d4a1c8e90",
                "method": "POST",
                "path": "/v1/emails",
                "status": 200,
                "duration_ms": 48,
                "ip_address": "203.0.113.10",
                "occurred_at": "2026-10-21T11:42:08Z",
            }
        ],
    }
    page: ApiKeyPage = {
        "data": [
            {
                "id": "api_1",
                "name": "Production",
                "prefix": "ibx",
                "short_token": "Q2pX7aN4",
                "created_at": "2026-10-21T09:00:00Z",
                "last_used_at": None,
                "status": "inactive",
                "permission": "sending",
                "scopes": [],
                "domain_id": "dom_1",
                "domain_name": "acme.dev",
                "expires_at": None,
            }
        ],
        "total": 1,
        "next_cursor": None,
        "prev_cursor": None,
    }
    unknown = {**key, "status": "revoked", "permission": "billing"}
    api = MockApi(json_reply(unknown), json_reply(page))
    inboxjot = api.client()

    assert inboxjot.api_keys.get("api_1") == unknown
    assert inboxjot.api_keys.list() == page


def test_creates_rolls_and_deletes_an_api_key() -> None:
    created: CreateApiKeyResponse = {
        "id": "api_1",
        "workspace_id": "ws_1",
        "creator_id": "usr_1",
        "name": "Browser",
        "prefix": "ibx",
        "short_token": "Q2pX7aN4",
        "long_token": "MfKQ9r1GKG3tZ8vQ2pX7aN4b",
        "status": "active",
        "permission": "tracking",
        "scopes": [],
        "domain_id": None,
        "ip_allowlist": [],
        "allowed_events": ["signed_up"],
        "signing_secret": "sk_1",
        "expires_at": "2027-01-19T09:00:00Z",
        "previous_short_token": None,
        "previous_long_token": None,
        "previous_expires_at": None,
        "last_used_at": None,
        "created_at": "2026-10-21T09:00:00Z",
        "updated_at": "2026-10-21T09:00:00Z",
    }
    rolled: RollApiKeyResponse = {
        "id": "api_1",
        "name": "Browser",
        "prefix": "ibx",
        "short_token": "Hk3Lm9Qz",
        "long_token": "Vb7Rt2Wq5Xn8Ys1Za4Pc6Md0",
        "previous_expires_at": "2026-10-21T10:00:00Z",
        "signing_secret": "sk_1",
    }
    api = MockApi(
        json_reply(created), json_reply(rolled), json_reply(rolled), json_reply({"status": "ok"})
    )
    inboxjot = api.client()
    body: CreateApiKeyOptions = {
        "name": "Browser",
        "permission": "tracking",
        "allowed_events": ["signed_up"],
    }

    assert inboxjot.api_keys.create(body) == created
    assert inboxjot.api_keys.roll("api_1", {"old_key_expires_in": "1h"}) == rolled
    assert inboxjot.api_keys.roll("api_1") == rolled
    assert inboxjot.api_keys.delete("api_1", idempotency_key="key_1") == {"status": "ok"}
    assert read_body(api.requests[0]) == body
    assert read_body(api.requests[1]) == {"old_key_expires_in": "1h"}
    assert read_body(api.requests[2]) == {}
    assert "Idempotency-Key" not in api.requests[0].headers
    assert "Idempotency-Key" not in api.requests[1].headers
    assert api.requests[3].headers["Idempotency-Key"] == "key_1"
