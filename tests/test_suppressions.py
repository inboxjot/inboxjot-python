from helpers import MockApi, check_routes, json_reply, read_body

from inboxjot.types import CreateSuppressionsResponse, SuppressionPage

BASE = "https://api.test/v1/suppressions"


def test_maps_each_method_to_its_route() -> None:
    check_routes(
        [
            (
                lambda i: i.suppressions.list({"reason": "bounce", "sort": "email"}),
                f"GET {BASE}?reason=bounce&sort=email",
            ),
            (lambda i: i.suppressions.create({"emails": ["riti@example.com"]}), f"POST {BASE}"),
            (lambda i: i.suppressions.delete("sup_1"), f"DELETE {BASE}/sup_1"),
        ]
    )


def test_adds_addresses_with_the_idempotency_key() -> None:
    added: CreateSuppressionsResponse = {"added": 1, "skipped": 1}
    api = MockApi(json_reply(added))

    result = api.client().suppressions.create(
        {"emails": ["riti@example.com", "arik@example.com"]}, idempotency_key="key_1"
    )

    request = api.requests[0]
    assert result == added
    assert read_body(request) == {"emails": ["riti@example.com", "arik@example.com"]}
    assert request.headers["Idempotency-Key"] == "key_1"


def test_decodes_suppressions() -> None:
    page: SuppressionPage = {
        "data": [
            {
                "id": "sup_1",
                "email": "riti@example.com",
                "reason": "bounce",
                "scope": "all",
                "expires_at": None,
                "details": "550 5.1.1 The mailbox does not exist",
                "source": None,
                "creator_name": None,
                "source_email_id": "em_1",
                "created_at": "2026-10-14T08:30:00Z",
            },
            {
                "id": "sup_2",
                "email": "arik@example.com",
                "reason": "manual",
                "scope": "marketing",
                "expires_at": "2026-11-14T08:30:00Z",
                "details": None,
                "source": "api",
                "creator_name": "Suhasinee Phan",
                "source_email_id": None,
                "created_at": "2026-10-14T08:30:00Z",
            },
        ],
        "next_cursor": None,
        "prev_cursor": None,
    }
    api = MockApi(json_reply(page), json_reply({"status": "ok"}))
    inboxjot = api.client()

    assert inboxjot.suppressions.list() == page
    assert inboxjot.suppressions.delete("sup_1") == {"status": "ok"}
