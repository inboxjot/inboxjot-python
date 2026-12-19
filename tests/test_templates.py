import pytest
from helpers import MockApi, api_error, check_routes, json_reply, read_body

from inboxjot import InboxjotError
from inboxjot.types import Template, TemplatePage

BASE = "https://api.test/v1/templates"


def test_maps_each_method_to_its_route() -> None:
    check_routes(
        [
            (lambda i: i.templates.list({"sort": "name"}), f"GET {BASE}?sort=name"),
            (lambda i: i.templates.create({"name": "Welcome"}), f"POST {BASE}"),
            (lambda i: i.templates.get("tpl_1"), f"GET {BASE}/tpl_1"),
            (lambda i: i.templates.update("tpl_1", {"subject": "Hi"}), f"PATCH {BASE}/tpl_1"),
            (lambda i: i.templates.delete("tpl_1"), f"DELETE {BASE}/tpl_1"),
            (lambda i: i.templates.publish("tpl_1"), f"POST {BASE}/tpl_1/publish"),
            (
                lambda i: i.templates.list_versions("tpl_1", {"filter": "all"}),
                f"GET {BASE}/tpl_1/versions?filter=all",
            ),
            (
                lambda i: i.templates.create_version("tpl_1", {"name": "v1"}),
                f"POST {BASE}/tpl_1/versions",
            ),
            (
                lambda i: i.templates.get_version("tpl_1", "ver_1"),
                f"GET {BASE}/tpl_1/versions/ver_1",
            ),
            (
                lambda i: i.templates.update_version("tpl_1", "ver_1", {"name": None}),
                f"PATCH {BASE}/tpl_1/versions/ver_1",
            ),
            (
                lambda i: i.templates.restore_version("tpl_1", "ver_1"),
                f"POST {BASE}/tpl_1/versions/ver_1/restore",
            ),
        ]
    )


def test_creates_an_html_template() -> None:
    api = MockApi(json_reply({}))

    api.client().templates.create(
        {"name": "Welcome", "editor": "html", "html": "<p>Hi</p>", "text": None}
    )

    assert read_body(api.requests[0]) == {
        "name": "Welcome",
        "editor": "html",
        "html": "<p>Hi</p>",
        "text": None,
    }


def test_sends_a_null_version_name() -> None:
    api = MockApi(json_reply({}))

    api.client().templates.update_version("tpl_1", "ver_1", {"name": None})

    assert read_body(api.requests[0]) == {"name": None}


def test_sends_if_match_and_does_not_retry_a_stale_update() -> None:
    api = MockApi(api_error(412, "precondition_failed"))

    with pytest.raises(InboxjotError) as raised:
        api.client().templates.update(
            "tpl_1", {"subject": "Hi"}, if_match='"v1"', idempotency_key="k1"
        )

    assert raised.value.name == "precondition_failed"
    assert len(api.requests) == 1
    assert api.requests[0].headers["If-Match"] == '"v1"'
    assert read_body(api.requests[0]) == {"subject": "Hi"}


def test_decodes_templates() -> None:
    template: Template = {
        "id": "tpl_1",
        "name": "Welcome",
        "alias": "welcome-email",
        "from": "Acme <hi@acme.dev>",
        "reply_to": None,
        "subject": "Hi",
        "preheader": "",
        "editor": "html",
        "html": "<p>Hi</p>",
        "text": "Hi",
        "text_mode": "generated",
        "published_version_id": None,
        "has_unpublished_changes": True,
        "created_at": "2026-10-20T09:00:00Z",
        "updated_at": "2026-10-20T09:00:00Z",
        "etag": '"v1"',
    }
    page: TemplatePage = {
        "data": [
            {
                "id": "tpl_1",
                "name": "Welcome",
                "alias": None,
                "from": "Acme <hi@acme.dev>",
                "subject": "Hi",
                "preheader": "",
                "stats": {"sent": 0, "opened": 0, "clicked": 0},
                "used_in": {"count": 0, "first": None},
                "created_at": "2026-10-20T09:00:00Z",
                "updated_at": "2026-10-20T09:00:00Z",
            }
        ],
        "next_cursor": None,
        "prev_cursor": None,
    }
    api = MockApi(json_reply(template), json_reply(page))
    inboxjot = api.client()

    assert inboxjot.templates.get("tpl_1") == template
    assert inboxjot.templates.list() == page
