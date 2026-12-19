from helpers import MockApi, check_routes, json_reply, read_body

from inboxjot.types import CreateExportOptions, Export

BASE = "https://api.test/v1/exports"


def test_maps_each_method_to_its_route() -> None:
    check_routes(
        [
            (lambda i: i.exports.list(), f"GET {BASE}"),
            (lambda i: i.exports.create({"kind": "contacts", "filters": {}}), f"POST {BASE}"),
            (lambda i: i.exports.get("exp_1"), f"GET {BASE}/exp_1"),
        ]
    )


def test_sends_the_kind_and_its_filters_with_the_idempotency_key() -> None:
    exports: list[CreateExportOptions] = [
        {"kind": "contacts", "filters": {"status": "subscribed", "segment_id": "seg_1"}},
        {"kind": "emails", "filters": {"status": "bounced", "source": "api", "ids": None}},
        {"kind": "suppressions", "filters": {"reason": "bounce"}},
        {"kind": "logs", "filters": {"outcome": "failed"}},
        {"kind": "audit_events", "filters": {"category": None}},
        {"kind": "webhook_deliveries", "filters": {"endpoint_id": "whk_1"}},
        {"kind": "analytics", "filters": {"from": "2026-10-01", "to": "2026-10-31"}},
        {"kind": "messages", "filters": {"inbox_id": "inb_1", "tag": "billing"}},
    ]
    api = MockApi(*[json_reply({}, 201) for _ in exports])
    inboxjot = api.client()

    for export in exports:
        inboxjot.exports.create(export, idempotency_key="key_1")

    assert [read_body(request) for request in api.requests] == exports
    assert api.requests[0].headers["Idempotency-Key"] == "key_1"


def test_decodes_exports() -> None:
    export: Export = {
        "id": "exp_1",
        "kind": "contacts",
        "status": "completed",
        "file_name": "contacts-acme-2026-10-14.csv",
        "row_count": 3230,
        "error": None,
        "created_at": "2026-10-14T08:30:00Z",
        "completed_at": "2026-10-14T08:30:12Z",
        "download_url": "https://files.test/exports/ws_1/exp_1",
    }
    queued: Export = {**export, "status": "queued", "completed_at": None, "download_url": None}
    api = MockApi(json_reply(export), json_reply([export, queued]))
    inboxjot = api.client()

    assert inboxjot.exports.get("exp_1") == export
    assert inboxjot.exports.list() == [export, queued]
