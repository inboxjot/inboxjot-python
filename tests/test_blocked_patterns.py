from helpers import MockApi, check_routes, json_reply, read_body

from inboxjot.types import BlockedPattern

BASE = "https://api.test/v1/blocked-patterns"


def test_maps_each_method_to_its_route() -> None:
    check_routes(
        [
            (
                lambda i: i.blocked_patterns.list({"query": "acme", "sort": "pattern"}),
                f"GET {BASE}?query=acme&sort=pattern",
            ),
            (lambda i: i.blocked_patterns.create({"pattern": "*@example.com"}), f"POST {BASE}"),
            (
                lambda i: i.blocked_patterns.update("bpt_1", {"description": "Partner"}),
                f"PATCH {BASE}/bpt_1",
            ),
            (lambda i: i.blocked_patterns.delete("bpt_1"), f"DELETE {BASE}/bpt_1"),
        ]
    )


def test_adds_a_pattern_and_clears_its_description() -> None:
    pattern: BlockedPattern = {
        "id": "bpt_1",
        "pattern": "*@example.com",
        "description": "Competitor",
        "creator_name": "Riti",
        "created_at": "2026-12-24T08:30:00Z",
        "updated_at": "2026-12-24T08:30:00Z",
    }
    api = MockApi(json_reply(pattern), json_reply({**pattern, "description": None}))
    inboxjot = api.client()

    added = inboxjot.blocked_patterns.create(
        {"pattern": "*@example.com", "description": "Competitor"}, idempotency_key="key_1"
    )
    cleared = inboxjot.blocked_patterns.update("bpt_1", {"description": None})

    assert added == pattern
    assert cleared["description"] is None
    assert api.requests[0].headers["Idempotency-Key"] == "key_1"
    assert read_body(api.requests[0]) == {"pattern": "*@example.com", "description": "Competitor"}
    assert read_body(api.requests[1]) == {"description": None}
