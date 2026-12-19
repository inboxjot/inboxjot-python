from helpers import MockApi, check_routes, json_reply

from inboxjot.types import ContactProperty

BASE = "https://api.test/v1/contact-properties"


def test_maps_each_method_to_its_route() -> None:
    check_routes([(lambda i: i.contact_properties.list(), f"GET {BASE}")])


def test_decodes_contact_properties() -> None:
    properties: list[ContactProperty] = [
        {
            "id": "cpr_1",
            "workspace_id": "ws_1",
            "key": "plan",
            "label": "Plan",
            "type": "choice",
            "options": ["free", "pro"],
            "created_at": "2026-09-02T10:12:00Z",
            "updated_at": "2026-09-02T10:12:00Z",
        },
        {
            "id": "cpr_2",
            "workspace_id": "ws_1",
            "key": "seats",
            "label": "Seats",
            "type": "number",
            "options": None,
            "created_at": "2026-09-02T10:12:00Z",
            "updated_at": "2026-09-02T10:12:00Z",
        },
    ]
    unknown = [{**properties[0], "type": "json"}]
    api = MockApi(json_reply(properties), json_reply(unknown))
    inboxjot = api.client()

    assert inboxjot.contact_properties.list() == properties
    assert inboxjot.contact_properties.list() == unknown
