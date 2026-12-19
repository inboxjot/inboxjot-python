from helpers import MockApi, check_routes, json_reply

from inboxjot.types import StatsReport, StatTotals

BASE = "https://api.test/v1/stats"


def test_maps_each_method_to_its_route() -> None:
    check_routes(
        [
            (
                lambda i: i.stats.get({"from": "2026-10-14", "to": "2026-10-15"}),
                f"GET {BASE}?from=2026-10-14&to=2026-10-15",
            ),
        ]
    )


def test_sends_every_filter() -> None:
    api = MockApi(json_reply({}))

    api.client().stats.get(
        {
            "from": "2026-10-14",
            "to": "2026-10-15",
            "tz": "Europe/Berlin",
            "domain_ids": "dom_1,dom_2",
            "kind": "campaign",
            "source": "api",
            "compare": True,
        }
    )

    assert dict(api.requests[0].url.params) == {
        "from": "2026-10-14",
        "to": "2026-10-15",
        "tz": "Europe/Berlin",
        "domain_ids": "dom_1,dom_2",
        "kind": "campaign",
        "source": "api",
        "compare": "true",
    }


def test_decodes_stats() -> None:
    total: StatTotals = {
        "sent": 120,
        "delivered": 118,
        "opened": 64,
        "clicked": 21,
        "bounced": 1,
        "soft_bounced": 1,
        "complained": 0,
        "unsubscribed": 2,
    }
    report: StatsReport = {
        "from": "2026-10-14",
        "to": "2026-10-14",
        "tz": "UTC",
        "stats": [{**total, "day": "2026-10-14"}],
        "total": total,
        "previous": {
            "from": "2026-10-13",
            "to": "2026-10-13",
            "stats": [{**total, "day": "2026-10-13"}],
            "total": total,
        },
        "domains": [{"domain_id": "dom_1", "sent": 120}],
        "links": [{"url": "https://acme.dev/pricing", "clicks": 18}],
        "sources": {"api": 100, "campaign": 20},
        "refreshed_at": "2026-10-15T14:02:33Z",
    }
    alone: StatsReport = {**report, "previous": None}
    api = MockApi(json_reply(report), json_reply(alone))
    inboxjot = api.client()

    assert inboxjot.stats.get({"from": "2026-10-14", "to": "2026-10-14", "compare": True}) == report
    assert inboxjot.stats.get({"from": "2026-10-14", "to": "2026-10-14"}) == alone
