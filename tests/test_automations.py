from helpers import MockApi, check_routes, json_reply, read_body

from inboxjot.types import AutomationDetail, AutomationPage

BASE = "https://api.test/v1/automations"


def test_maps_each_method_to_its_route() -> None:
    check_routes(
        [
            (
                lambda i: i.automations.list({"status": "on,off", "sort": "name"}),
                f"GET {BASE}?status=on%2Coff&sort=name",
            ),
            (lambda i: i.automations.get("aut_1"), f"GET {BASE}/aut_1"),
            (
                lambda i: i.automations.update_status("aut_1", {"status": "on"}),
                f"POST {BASE}/aut_1/status",
            ),
            (lambda i: i.automations.create({"name": "Welcome"}), f"POST {BASE}"),
            (lambda i: i.automations.update("aut_1", {"name": "Hello"}), f"PATCH {BASE}/aut_1"),
            (lambda i: i.automations.delete("aut_1"), f"DELETE {BASE}/aut_1"),
        ]
    )


def test_sends_the_new_status_with_the_idempotency_key() -> None:
    api = MockApi(json_reply({}))

    api.client().automations.update_status("aut_1", {"status": "off"}, idempotency_key="key_1")

    request = api.requests[0]
    assert read_body(request) == {"status": "off"}
    assert request.headers["Idempotency-Key"] == "key_1"


def test_sends_the_changes_with_if_match() -> None:
    api = MockApi(json_reply({}))

    api.client().automations.update(
        "aut_1",
        {
            "steps": {
                "s1": {"id": "s1", "type": "wait", "amount": 1, "unit": "days", "next": None}
            },
            "first_step_id": "s1",
            "exit": None,
            "exit_waiting_contacts": True,
        },
        if_match='"v1"',
    )

    request = api.requests[0]
    assert read_body(request) == {
        "steps": {"s1": {"id": "s1", "type": "wait", "amount": 1, "unit": "days", "next": None}},
        "first_step_id": "s1",
        "exit": None,
        "exit_waiting_contacts": True,
    }
    assert request.headers["If-Match"] == '"v1"'


def test_decodes_automations() -> None:
    automation: AutomationDetail = {
        "id": "aut_1",
        "workspace_id": "ws_1",
        "name": "Welcome series",
        "description": None,
        "status": "on",
        "trigger": {
            "type": "event",
            "event": "user.created",
            "conditions": {
                "match": "all",
                "rules": [
                    {"field": "plan", "operator": "in", "value": ["pro", "team"]},
                    {
                        "match": "any",
                        "rules": [{"field": "seats", "operator": "between", "value": [2, 10]}],
                    },
                ],
            },
        },
        "steps": {
            "s1": {
                "id": "s1",
                "type": "send_email",
                "template_id": "tpl_1",
                "from": "",
                "subject": "",
                "next": "s2",
            },
            "s2": {"id": "s2", "type": "wait", "amount": 2, "unit": "days", "next": "s3"},
            "s3": {
                "id": "s3",
                "type": "random_split",
                "paths": [
                    {"percent": 50, "next": None},
                    {"name": "B", "percent": 50, "next": None},
                ],
            },
        },
        "first_step_id": "s1",
        "exit": {"events": [{"event": "user.deleted"}]},
        "allow_reentry": False,
        "entered_count": 120,
        "active_count": 14,
        "completed_count": 100,
        "exited_count": 6,
        "sent_count": 118,
        "creator_id": "usr_1",
        "turned_on_at": "2026-10-01T12:00:00Z",
        "created_at": "2026-09-28T09:00:00Z",
        "updated_at": "2026-10-01T12:00:00Z",
        "trigger_label": "user.created",
        "templates": [
            {
                "id": "tpl_1",
                "name": "Welcome",
                "subject": "Welcome to Acme",
                "from": "Acme <hello@acme.dev>",
                "preheader": "Here is how to start.",
            }
        ],
        "segments": [{"id": "sg_1", "name": "Beta", "type": "static"}],
        "step_stats": {
            "s1": {
                "waiting": 0,
                "sent": 118,
                "opened": 74,
                "clicked": 21,
                "unsubscribed": 1,
                "yes": 0,
                "no": 0,
                "paths": [],
            }
        },
        "problems": [{"step_id": "s1", "message": "Choose a template."}],
        "etag": '"v1"',
    }
    page: AutomationPage = {
        "data": [
            {
                "id": "aut_1",
                "name": "Welcome series",
                "description": None,
                "status": "draft",
                "trigger": None,
                "entered_count": 0,
                "active_count": 0,
                "sent_count": 0,
                "turned_on_at": None,
                "created_at": "2026-09-28T09:00:00Z",
                "updated_at": "2026-09-28T09:00:00Z",
                "trigger_label": None,
            }
        ],
        "next_cursor": None,
        "prev_cursor": None,
    }
    unknown = {**automation, "status": "archived"}
    api = MockApi(json_reply(unknown), json_reply(page))
    inboxjot = api.client()

    assert inboxjot.automations.get("aut_1") == unknown
    assert inboxjot.automations.list() == page
