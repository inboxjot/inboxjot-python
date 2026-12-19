from helpers import MockApi, check_routes, json_reply, read_body

from inboxjot.types import ContactImport, ContactImportUploadTarget, CreateContactImportOptions

BASE = "https://api.test/v1/contact-imports"


def test_maps_each_method_to_its_route() -> None:
    contact_import: CreateContactImportOptions = {
        "file_key": "imports/ws_1/a.csv",
        "file_name": "contacts.csv",
        "total_rows": 3,
        "mapping": {"Email": "email"},
    }

    check_routes(
        [
            (lambda i: i.contact_imports.list(), f"GET {BASE}"),
            (
                lambda i: i.contact_imports.create_upload_url(
                    {"content_type": "text/csv", "size": 1024}
                ),
                f"POST {BASE}/presign",
            ),
            (lambda i: i.contact_imports.create(contact_import), f"POST {BASE}"),
            (lambda i: i.contact_imports.get("imp_1"), f"GET {BASE}/imp_1"),
        ]
    )


def test_starts_an_import_with_the_idempotency_key() -> None:
    contact_import: CreateContactImportOptions = {
        "file_key": "imports/ws_1/a.csv",
        "file_name": "contacts.csv",
        "total_rows": 3,
        "mapping": {"Email": "email", "First name": "first_name", "Notes": None},
        "segment_id": "seg_1",
        "topic_id": None,
        "topic_consent": None,
    }
    api = MockApi(json_reply({}, 201))

    api.client().contact_imports.create(contact_import, idempotency_key="key_1")

    request = api.requests[0]
    assert read_body(request) == contact_import
    assert request.headers["Idempotency-Key"] == "key_1"


def test_decodes_contact_imports() -> None:
    target: ContactImportUploadTarget = {
        "upload_url": "https://uploads.test/imports/ws_1/a.csv",
        "key": "imports/ws_1/a.csv",
    }
    contact_import: ContactImport = {
        "id": "imp_1",
        "workspace_id": "ws_1",
        "file_name": "contacts.csv",
        "file_key": None,
        "mapping": {"Email": "email", "Notes": None},
        "status": "completed",
        "total_rows": 3,
        "processed_rows": 3,
        "created_count": 2,
        "updated_count": 0,
        "skipped_count": 1,
        "errors": [{"row": 3, "email": "", "reason": "Not a valid email address"}],
        "creator_id": "usr_1",
        "completed_at": "2026-10-14T08:31:00Z",
        "created_at": "2026-10-14T08:30:00Z",
        "updated_at": "2026-10-14T08:31:00Z",
        "segment_id": None,
        "topic_id": None,
    }
    api = MockApi(json_reply(target), json_reply(contact_import), json_reply([contact_import]))
    inboxjot = api.client()

    assert (
        inboxjot.contact_imports.create_upload_url({"content_type": "text/csv", "size": 1024})
        == target
    )
    assert inboxjot.contact_imports.get("imp_1") == contact_import
    assert inboxjot.contact_imports.list() == [contact_import]
