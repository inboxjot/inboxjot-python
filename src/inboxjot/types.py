from typing import Any, Literal, TypedDict

EmailStatus = Literal[
    "scheduled",
    "queued",
    "sending",
    "sent",
    "soft_bounced",
    "delivered",
    "opened",
    "clicked",
    "bounced",
    "rejected",
    "failed",
    "canceled",
    "complained",
]
ContactStatus = Literal["subscribed", "pending", "not_subscribed", "unsubscribed"]
ContactSort = Literal["added", "contact", "last_activity"]
EmailSource = Literal["api", "smtp", "dashboard", "mcp", "campaign", "automation", "forward"]
SortDirection = Literal["asc", "desc"]
EmailEditor = Literal["visual", "html"]
TextMode = Literal["generated", "custom"]
TopicChoiceStatus = Literal["subscribed", "unsubscribed"]
BrandChoiceStatus = Literal["subscribed", "unsubscribed"]
UnsubscribeSource = Literal["contact", "team"]
EmailActor = Literal["human", "apple_mpp", "scanner", "unknown"]
BounceType = Literal["permanent", "transient", "undetermined"]
ComplaintType = Literal["abuse"]
EmailStatusOp = Literal["is", "not"]
EmailSort = Literal["sent", "to"]
CampaignStatus = Literal["draft", "scheduled", "sending", "paused", "failed", "sent", "canceled"]
CampaignPauseReason = Literal[
    "manual",
    "daily_limit",
    "gradual",
    "bounce_rate",
    "complaint_rate",
    "sending_paused",
    "domain_unverified",
    "no_plan",
    "plan_limit",
]
CampaignSort = Literal["sent", "name"]
VersionFilter = Literal["all", "saved"]
DocumentVersionReason = Literal[
    "checkpoint",
    "manual",
    "before_agent_edit",
    "before_restore",
    "restored",
    "published",
]
DocumentVersionEditorKind = Literal["user", "agent", "api"]
TemplateSort = Literal["updated", "created", "name"]
DomainStatus = Literal["not_started", "pending", "verified", "failed", "temporary_failure"]
RecordKind = Literal["dkim", "return_path", "dmarc", "tracking_cname", "tracking_caa"]
ConsentSource = Literal[
    "one_click",
    "preferences",
    "complaint",
    "form",
    "confirmation",
    "dashboard",
    "api",
    "mcp",
    "import",
    "automation",
]
SuppressionReason = Literal["bounce", "complaint", "manual"]
SuppressionScope = Literal["all", "marketing"]
BlockedPatternSort = Literal["created", "updated", "pattern"]
TrackingStatus = Literal["not_started", "pending", "issuing", "verified", "failed"]
ImageType = Literal["png", "jpeg", "gif"]
ImageContentType = Literal["image/png", "image/jpeg", "image/gif"]
SegmentType = Literal["static", "dynamic"]
SegmentSort = Literal["created", "name", "contacts"]
Match = Literal["all", "any"]
TopicVisibility = Literal["public", "private"]
EndpointStatus = Literal["enabled", "disabled"]
InboxDestination = Literal["webhook", "api", "forward"]
InboxForwardStatus = Literal["awaiting_approval", "pending", "confirmed"]
InboxStatus = Literal["receiving", "paused", "pending"]
InboundMessageStatus = Literal[
    "stored", "delivered", "retrying", "failed", "held", "rejected", "paused", "waiting"
]
InboundStatusReason = Literal[
    "spam",
    "virus",
    "too_large",
    "too_many_attachments",
    "too_large_to_forward",
    "forward_loop",
    "no_sending_domain",
    "send_limit",
    "forward_blocked",
    "endpoint_removed",
]
InboundStatus = Literal["stored", "delivered", "retrying", "failed", "held", "rejected"]
InboundVerdict = Literal["pass", "fail", "gray", "processing_failed"]
InboundDeliveryStatus = Literal["succeeded", "retrying", "failed"]
InboundThreadEventKind = Literal[
    "message_written", "message_replied", "reply_sent", "message_fetched", "webhook_delivery"
]
InboundThreadMessageKind = Literal["received", "sent"]
CampaignVariant = Literal["a", "b"]
AutomationState = Literal["draft", "on", "off"]
AutomationStatus = Literal["on", "off"]
AutomationWaitUnit = Literal["minutes", "hours", "days"]
AutomationWaitDay = Literal["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
AutomationTimeoutAction = Literal["continue", "branch"]
AutomationTopicAction = Literal["subscribe", "unsubscribe"]
AutomationSegmentAction = Literal["add", "remove"]
AbTestMode = Literal["split", "winner"]
GradualGrowth = Literal["fixed", "1.25x", "1.5x", "1.75x", "2x"]
ApiKeyStatus = Literal["active", "inactive"]
ApiKeyPermission = Literal["full", "sending", "tracking", "custom"]
ApiKeyScope = Literal[
    "emails:read",
    "emails:write",
    "inbound:read",
    "inbound:write",
    "contacts:read",
    "contacts:write",
    "campaigns:read",
    "campaigns:write",
    "automations:read",
    "automations:write",
    "templates:read",
    "templates:write",
    "domains:read",
    "domains:write",
    "webhooks:read",
    "webhooks:write",
    "settings:read",
    "settings:write",
    "api_keys:read",
    "api_keys:write",
]
ContactPropertyType = Literal["text", "number", "boolean", "date", "choice"]
LogOutcome = Literal["succeeded", "failed"]
CallerKind = Literal["key", "app"]
SuppressionSource = Literal["user", "api", "dashboard"]
SegmentOperator = Literal[
    "is",
    "is_not",
    "contains",
    "not_contains",
    "starts_with",
    "ends_with",
    "is_set",
    "is_not_set",
    "equals",
    "not_equals",
    "greater_than",
    "greater_than_or_equal",
    "less_than",
    "less_than_or_equal",
    "between",
    "within",
    "not_within",
    "before",
    "after",
    "in_next",
    "more_than_ago",
    "anniversary",
    "in",
    "not_in",
    "at_least",
    "never",
]
Operator = Literal[
    SegmentOperator,
    "happened",
    "not_happened",
    "opened",
    "not_opened",
    "clicked",
    "not_clicked",
]
SegmentMatch = Match

ErrorName = Literal[
    "validation_error",
    "not_found",
    "unauthorized",
    "forbidden",
    "internal_server_error",
    "bad_request",
    "user_not_verified",
    "domain_not_verified",
    "rate_limit_exceeded",
    "conflict",
    "contacts_waiting",
    "precondition_failed",
    "limit_exceeded",
    "test_mode",
    "reauthentication_required",
    "invalid_idempotency_key",
    "concurrent_idempotent_requests",
    "invalid_idempotent_request",
    "payload_too_large",
    "unsupported_media_type",
    "service_unavailable",
    "unknown_error",
]

Recipients = str | list[str]
ContactPropertyValue = str | float | bool | None


class StatusOk(TypedDict):
    status: str


class ErrorItem(TypedDict):
    location: str
    message: str


class EmailTag(TypedDict):
    name: str
    value: str


class _TemplateRefRequired(TypedDict):
    id: str


class TemplateRef(_TemplateRefRequired, total=False):
    variables: dict[str, Any]


class _AttachmentInputRequired(TypedDict):
    filename: str


class AttachmentInput(_AttachmentInputRequired, total=False):
    content: str | None
    content_id: str | None
    content_type: str | None
    path: str | None


_BatchEmailFields = TypedDict(
    "_BatchEmailFields",
    {
        "from": str | None,
        "cc": Recipients,
        "bcc": Recipients,
        "reply_to": Recipients,
        "subject": str | None,
        "html": str | None,
        "text": str | None,
        "headers": dict[str, str],
        "tags": list[EmailTag],
        "template": TemplateRef | None,
        "open_tracking": bool,
        "click_tracking": bool,
    },
    total=False,
)


class BatchEmailOptions(_BatchEmailFields):
    to: Recipients


class SendEmailOptions(BatchEmailOptions, total=False):
    attachments: list[AttachmentInput]
    scheduled_at: str | None


class SendEmailResponse(TypedDict):
    id: str


class BatchEmailResponse(TypedDict):
    data: list[SendEmailResponse]


Email = TypedDict(
    "Email",
    {
        "id": str,
        "from": str,
        "to": list[str],
        "cc": list[str],
        "bcc": list[str],
        "subject": str,
        "tags": list[EmailTag],
        "status": EmailStatus,
        "source": EmailSource,
        "created_at": str,
        "scheduled_at": str | None,
        "sent_at": str | None,
    },
)


class ListEmailsOptions(TypedDict, total=False):
    query: str
    status: str
    status_op: EmailStatusOp
    source: EmailSource
    sent_after: str
    sent_before: str
    sort: EmailSort
    direction: SortDirection
    after: str | None
    before: str | None
    per_page: int


class EmailPage(TypedDict):
    data: list[Email]
    next_cursor: str | None
    prev_cursor: str | None


class UpdateEmailOptions(TypedDict):
    scheduled_at: str


class UpdateEmailResponse(TypedDict):
    id: str
    scheduled_at: str | None


class CancelEmailResponse(TypedDict):
    id: str
    status: EmailStatus


class Attachment(TypedDict):
    id: str
    filename: str
    content_type: str
    content_disposition: str
    content_id: str | None
    size: int
    download_url: str | None
    expires_at: str | None
    deleted_at: str | None


class AttachmentList(TypedDict):
    data: list[Attachment]


class EmailTimelineEvent(TypedDict):
    event_id: str
    type: str
    recipient: str
    occurred_at: str
    user_agent: str
    ip_address: str
    client: str
    browser: str
    os: str
    device_type: str
    device: str
    country_code: str
    country: str
    region: str
    city: str
    latitude: float | None
    longitude: float | None
    link: str
    bounce_type: str
    bounce_sub: str
    smtp_response: str
    remote_mta_ip: str
    processing_time_ms: int
    diagnostic_code: str
    error_message: str


class EmailEventList(TypedDict):
    data: list[EmailTimelineEvent]


class ContactFields(TypedDict, total=False):
    user_id: str | None
    first_name: str | None
    last_name: str | None
    language: str | None
    timezone: str | None
    notes: str | None
    properties: dict[str, ContactPropertyValue] | None
    segment_ids: list[str] | None
    subscribed: bool | None


class CreateContactOptions(ContactFields):
    email: str


class TopicChoice(TypedDict):
    id: str
    status: TopicChoiceStatus


class BrandChoice(TypedDict):
    id: str
    status: BrandChoiceStatus


class UpdateContactOptions(ContactFields, total=False):
    topics: list[TopicChoice] | None
    brands: list[BrandChoice] | None


class SegmentRef(TypedDict):
    id: str
    name: str


class ContactTopic(TypedDict):
    id: str
    name: str
    status: ContactStatus | None
    subscribed: bool


class ContactBrand(TypedDict):
    id: str
    name: str
    status: BrandChoiceStatus
    paused_until: str | None
    unsubscribed_at: str | None
    unsubscribe_source: UnsubscribeSource | None


class Contact(TypedDict):
    id: str
    email: str
    user_id: str | None
    first_name: str | None
    last_name: str | None
    language: str
    timezone: str | None
    status: ContactStatus
    properties: dict[str, ContactPropertyValue]
    segments: list[SegmentRef]
    topics: list[ContactTopic]
    brands: list[ContactBrand]
    created_at: str
    updated_at: str


class CreateContactResponse(Contact):
    created: bool


class ListContactsOptions(TypedDict, total=False):
    sort: ContactSort
    direction: SortDirection
    status: ContactStatus
    segment_id: str
    query: str
    after: str | None
    before: str | None
    per_page: int


class ContactLastActivity(TypedDict):
    type: str
    at: str


class ContactListItem(TypedDict):
    id: str
    email: str
    first_name: str | None
    last_name: str | None
    properties: dict[str, ContactPropertyValue]
    status: ContactStatus
    is_suppressed: bool
    segments: list[SegmentRef]
    last_activity: ContactLastActivity | None
    created_at: str


class ContactPage(TypedDict):
    data: list[ContactListItem]
    total: int
    next_cursor: str | None
    prev_cursor: str | None


DeleteContactResponse = StatusOk


class EraseContactOptions(TypedDict):
    email: str


class EraseContactResponse(TypedDict):
    status: Literal["queued"]


class ListContactEventsOptions(TypedDict, total=False):
    event: str
    after: str | None
    before: str | None
    per_page: int


class ContactEventListItem(TypedDict):
    id: str
    event: str
    properties: dict[str, Any]
    source: str
    occurred_at: str


class ContactEventPage(TypedDict):
    data: list[ContactEventListItem]
    next_cursor: str | None
    prev_cursor: str | None


class _SendEventRequired(TypedDict):
    event: str


class SendEventOptions(_SendEventRequired, total=False):
    id: str
    email: str
    user_id: str
    occurred_at: str
    properties: dict[str, Any]


class SendEventResponse(TypedDict):
    contact_id: str


class BatchEventResponse(TypedDict):
    data: list[SendEventResponse]


_EmailEventRequired = TypedDict(
    "_EmailEventRequired",
    {
        "email_id": str,
        "from": str,
        "to": list[str],
        "subject": str,
    },
)


class EmailEventData(_EmailEventRequired, total=False):
    tags: list[EmailTag]


class EmailOpenedData(EmailEventData):
    actor: EmailActor


class EmailClickedData(EmailOpenedData, total=False):
    link: str


class EmailBounce(TypedDict):
    type: BounceType
    message: str


class EmailBouncedData(EmailEventData):
    bounce: EmailBounce


class EmailComplaint(TypedDict):
    type: ComplaintType


class EmailComplainedData(EmailEventData):
    complaint: EmailComplaint


class EmailFailedData(EmailEventData):
    reason: str


class ContactEventData(TypedDict):
    contact_id: str
    email: str
    first_name: str | None
    last_name: str | None
    language: str
    status: ContactStatus
    properties: dict[str, ContactPropertyValue]
    created_at: str
    updated_at: str


class ContactRefData(TypedDict):
    contact_id: str
    email: str
    user_id: str | None


class _ConsentCauseDataRequired(TypedDict):
    source: ConsentSource


class ConsentCauseData(_ConsentCauseDataRequired, total=False):
    email_id: str
    tags: list[EmailTag]


class ContactBrandData(ContactRefData, ConsentCauseData):
    brand_id: str


class ContactTopicData(ContactRefData, ConsentCauseData):
    topic_id: str


class CampaignSentData(TypedDict):
    campaign_id: str
    name: str
    topic_id: str
    queued_count: int
    skipped_count: int
    started_at: str | None
    completed_at: str


class _SuppressionEventDataRequired(TypedDict):
    suppression_id: str
    email: str
    reason: SuppressionReason
    scope: SuppressionScope
    expires_at: str | None


class SuppressionEventData(_SuppressionEventDataRequired, total=False):
    email_id: str
    tags: list[EmailTag]


class _DomainRecordRequired(TypedDict):
    kind: RecordKind
    type: str
    name: str
    value: str
    status: DomainStatus


class DomainRecord(_DomainRecordRequired, total=False):
    priority: int


class DomainEventData(TypedDict):
    domain_id: str
    name: str
    status: DomainStatus
    region: str
    records: list[DomainRecord]


class _WebhookEventBase(TypedDict):
    id: str
    created_at: str


class EmailEvent(_WebhookEventBase):
    type: Literal["email.sent", "email.delivered", "email.delivery_delayed", "email.unsubscribed"]
    data: EmailEventData


class EmailOpenedEvent(_WebhookEventBase):
    type: Literal["email.opened"]
    data: EmailOpenedData


class EmailClickedEvent(_WebhookEventBase):
    type: Literal["email.clicked"]
    data: EmailClickedData


class EmailBouncedEvent(_WebhookEventBase):
    type: Literal["email.bounced"]
    data: EmailBouncedData


class EmailComplainedEvent(_WebhookEventBase):
    type: Literal["email.complained"]
    data: EmailComplainedData


class EmailFailedEvent(_WebhookEventBase):
    type: Literal["email.rejected", "email.failed"]
    data: EmailFailedData


class ContactEvent(_WebhookEventBase):
    type: Literal["contact.created", "contact.updated", "contact.deleted"]
    data: ContactEventData


class InboundAttachmentData(TypedDict):
    id: str
    filename: str
    content_type: str
    size: int
    content_id: str | None
    disposition: str | None


class InboundAuthenticationData(TypedDict):
    spf: InboundVerdict | None
    dkim: InboundVerdict | None
    dmarc: InboundVerdict | None


InboundEmailData = TypedDict(
    "InboundEmailData",
    {
        "message_id": str,
        "inbox_id": str | None,
        "thread_id": str | None,
        "from": str,
        "to": list[str],
        "cc": list[str],
        "recipient": str,
        "subject": str,
        "message_header_id": str | None,
        "in_reply_to": str | None,
        "received_at": str,
        "status": InboundStatus,
        "tags": list[str],
        "attachments": list[InboundAttachmentData],
        "authentication": InboundAuthenticationData,
        "spam": InboundVerdict | None,
        "virus": InboundVerdict | None,
    },
)


class InboundEmailEvent(_WebhookEventBase):
    type: Literal["email.received", "email.held"]
    data: InboundEmailData


class ContactBrandEvent(_WebhookEventBase):
    type: Literal["contact.subscribed", "contact.unsubscribed"]
    data: ContactBrandData


class ContactTopicEvent(_WebhookEventBase):
    type: Literal["contact.topic.subscribed", "contact.topic.unsubscribed"]
    data: ContactTopicData


class CampaignSentEvent(_WebhookEventBase):
    type: Literal["campaign.sent"]
    data: CampaignSentData


class SuppressionEvent(_WebhookEventBase):
    type: Literal["suppression.created", "suppression.deleted"]
    data: SuppressionEventData


class DomainEvent(_WebhookEventBase):
    type: Literal["domain.verified", "domain.failed"]
    data: DomainEventData


WebhookEvent = (
    EmailEvent
    | EmailOpenedEvent
    | EmailClickedEvent
    | EmailBouncedEvent
    | EmailComplainedEvent
    | EmailFailedEvent
    | ContactEvent
    | InboundEmailEvent
    | ContactBrandEvent
    | ContactTopicEvent
    | CampaignSentEvent
    | SuppressionEvent
    | DomainEvent
)
WebhookEventType = Literal[
    "email.sent",
    "email.delivered",
    "email.opened",
    "email.clicked",
    "email.bounced",
    "email.complained",
    "email.delivery_delayed",
    "email.rejected",
    "email.failed",
    "email.unsubscribed",
    "contact.created",
    "contact.updated",
    "contact.deleted",
    "email.received",
    "email.held",
    "contact.subscribed",
    "contact.unsubscribed",
    "contact.topic.subscribed",
    "contact.topic.unsubscribed",
    "campaign.sent",
    "suppression.created",
    "suppression.deleted",
    "domain.verified",
    "domain.failed",
]


class ListWebhooksOptions(TypedDict, total=False):
    after: str | None
    before: str | None
    per_page: int


class UpdateWebhookResponse(TypedDict):
    id: str
    name: str
    url: str
    events: list[WebhookEventType]
    status: EndpointStatus
    disabled_reason: str | None
    created_at: str
    updated_at: str


class WebhookListItem(UpdateWebhookResponse):
    success_rate: float | None
    last_delivery_at: str | None


class WebhookPage(TypedDict):
    data: list[WebhookListItem]
    next_cursor: str | None
    prev_cursor: str | None


class CreateWebhookOptions(TypedDict):
    name: str
    url: str
    events: list[WebhookEventType]


class CreateWebhookResponse(UpdateWebhookResponse):
    secret: str


class WebhookDelivery(TypedDict):
    delivery_id: str
    event_id: str
    event_type: str
    endpoint_id: str
    email_id: str
    status: int
    attempt: int
    duration_ms: int
    created_at: str
    last_attempt_at: str
    next_attempt_at: str | None


class Webhook(UpdateWebhookResponse):
    deliveries_24h: int
    success_rate: float | None
    avg_duration_ms: int | None
    retrying: int
    recent_deliveries: list[WebhookDelivery]


class UpdateWebhookOptions(TypedDict, total=False):
    name: str | None
    url: str | None
    events: list[WebhookEventType] | None
    status: EndpointStatus | None


DeleteWebhookResponse = StatusOk


class WebhookSecret(TypedDict):
    secret: str


class SendWebhookTestResponse(TypedDict):
    delivery_id: str


class ListWebhookDeliveriesOptions(TypedDict, total=False):
    endpoint_id: str
    event_type: str
    outcome: str
    query: str
    direction: SortDirection
    after: str | None
    before: str | None
    per_page: int


class WebhookDeliveryListItem(WebhookDelivery):
    endpoint_name: str | None


class WebhookDeliveryPage(TypedDict):
    data: list[WebhookDeliveryListItem]
    next_cursor: str | None
    prev_cursor: str | None


WebhookDeliveryHeaders = TypedDict(
    "WebhookDeliveryHeaders",
    {
        "Content-Type": str,
        "User-Agent": str,
        "webhook-id": str,
        "webhook-timestamp": str,
        "webhook-signature": str,
    },
)


class WebhookDeliveryAttempt(TypedDict):
    attempt: int
    status: int
    duration_ms: int
    error: str
    response_body: str
    attempted_at: str


class WebhookDeliveryDetail(TypedDict):
    delivery_id: str
    event_id: str
    event_type: str
    email_id: str
    endpoint_id: str
    endpoint_name: str | None
    endpoint_url: str | None
    payload: str
    created_at: str
    next_attempt_at: str | None
    headers: WebhookDeliveryHeaders
    attempts: list[WebhookDeliveryAttempt]


ReplayWebhookDeliveryResponse = SendWebhookTestResponse


class Named(TypedDict):
    id: str
    name: str


class CampaignSummary(TypedDict):
    delivered: int
    opened: int
    clicked: int


class CampaignListItem(TypedDict):
    id: str
    name: str
    status: CampaignStatus
    subject: str
    include_segments: list[Named]
    exclude_segments: list[Named]
    topic: Named | None
    audience_count: int | None
    queued_count: int
    skipped_count: int
    paused_reason: CampaignPauseReason | None
    scheduled_at: str | None
    started_at: str | None
    completed_at: str | None
    created_at: str
    updated_at: str
    stats: CampaignSummary | None


class CampaignPage(TypedDict):
    data: list[CampaignListItem]
    next_cursor: str | None
    prev_cursor: str | None


class ListCampaignsOptions(TypedDict, total=False):
    query: str
    status: str
    sort: CampaignSort
    direction: SortDirection
    after: str | None
    before: str | None
    per_page: int


class AbTestVariantOptions(TypedDict, total=False):
    subject: str | None
    preheader: str | None
    editor: EmailEditor | None
    html: str | None
    text: str | None
    content: dict[str, Any] | None


class AbTestOptions(TypedDict, total=False):
    mode: AbTestMode | None
    test_percent: int | None
    test_minutes: int | None
    b: AbTestVariantOptions | None


class UtmOptions(TypedDict, total=False):
    source: str | None
    medium: str | None
    campaign: str | None


CreateCampaignOptions = TypedDict(
    "CreateCampaignOptions",
    {
        "name": str | None,
        "from": str | None,
        "reply_to": str | None,
        "subject": str | None,
        "preheader": str | None,
        "editor": EmailEditor | None,
        "html": str | None,
        "text": str | None,
        "content": dict[str, Any] | None,
        "template_id": str | None,
        "include_segment_ids": list[str] | None,
        "exclude_segment_ids": list[str] | None,
        "topic_id": str | None,
        "ab_test": AbTestOptions | None,
        "utm": UtmOptions | None,
    },
    total=False,
)
UpdateCampaignOptions = CreateCampaignOptions


class _AbTestVariantRequired(TypedDict):
    subject: str
    preheader: str
    editor: EmailEditor
    html: str | None
    text: str | None
    text_mode: TextMode


class AbTestVariant(_AbTestVariantRequired, total=False):
    content: dict[str, Any]


class AbTest(TypedDict):
    mode: AbTestMode
    test_percent: int
    test_minutes: int
    b: AbTestVariant


class GradualSend(TypedDict):
    first_day: int
    growth: GradualGrowth
    restart_offset: int


class Utm(TypedDict):
    source: str
    medium: str
    campaign: str


Campaign = TypedDict(
    "Campaign",
    {
        "id": str,
        "name": str,
        "status": CampaignStatus,
        "from": str,
        "reply_to": str | None,
        "subject": str,
        "preheader": str,
        "editor": EmailEditor,
        "html": str | None,
        "text": str | None,
        "text_mode": TextMode,
        "template_id": str | None,
        "template": Named | None,
        "include_segment_ids": list[str],
        "include_segments": list[Named],
        "exclude_segment_ids": list[str],
        "exclude_segments": list[Named],
        "topic_id": str,
        "topic": Named | None,
        "audience_count": int | None,
        "queued_count": int,
        "skipped_count": int,
        "paused_reason": CampaignPauseReason | None,
        "failure_reason": str | None,
        "scheduled_at": str | None,
        "started_at": str | None,
        "completed_at": str | None,
        "send_in_contact_time_zone": bool,
        "local_send_at": str | None,
        "time_zone": str | None,
        "ab_test": AbTest | None,
        "ab_winner": CampaignVariant | None,
        "gradual": GradualSend | None,
        "utm": Utm | None,
        "created_at": str,
        "updated_at": str,
    },
)
DeleteCampaignResponse = StatusOk


class GradualSendOptions(TypedDict):
    first_day: int
    growth: GradualGrowth


class SendAbTestOptions(TypedDict, total=False):
    mode: AbTestMode | None
    test_percent: int | None
    test_minutes: int | None


class SendCampaignOptions(TypedDict, total=False):
    scheduled_at: str | None
    send_in_contact_time_zone: bool
    time_zone: str | None
    gradual: GradualSendOptions | None
    ab_test: SendAbTestOptions | None


class _SendCampaignTestRequired(TypedDict):
    to: list[str]


class SendCampaignTestOptions(_SendCampaignTestRequired, total=False):
    variant: CampaignVariant


class SendCampaignTestResponse(TypedDict):
    ids: list[str]


class AbTestVariantReport(TypedDict):
    sent: int
    delivered: int
    opened: int
    clicked: int
    subject: str
    preheader: str
    html: str | None


class AbTestReport(TypedDict):
    mode: AbTestMode
    test_percent: int
    test_minutes: int
    ends_at: str | None
    winner: CampaignVariant | None
    is_significant: bool
    a: AbTestVariantReport
    b: AbTestVariantReport


class PickAbTestWinnerOptions(TypedDict):
    variant: CampaignVariant


class ListVersionsOptions(TypedDict, total=False):
    filter: VersionFilter
    after: str | None
    before: str | None
    per_page: int


class DocumentVersionEditor(TypedDict):
    kind: DocumentVersionEditorKind
    id: str
    name: str


class DocumentVersion(TypedDict):
    id: str
    reason: DocumentVersionReason
    name: str | None
    editors: list[DocumentVersionEditor]
    created_at: str


class DocumentVersionPage(TypedDict):
    data: list[DocumentVersion]
    total: int
    next_cursor: str | None
    prev_cursor: str | None


_DocumentVersionContent = TypedDict(
    "_DocumentVersionContent",
    {
        "from": str,
        "reply_to": str | None,
        "subject": str,
        "preheader": str,
        "editor": EmailEditor,
        "html": str,
        "text": str,
        "text_mode": TextMode,
        "content": dict[str, Any],
    },
)


class DocumentVersionDetail(DocumentVersion, _DocumentVersionContent):
    pass


class CreateVersionOptions(TypedDict):
    name: str


class UpdateVersionOptions(TypedDict):
    name: str | None


class CampaignVersionVariantOptions(TypedDict, total=False):
    variant: CampaignVariant


class ListCampaignVersionsOptions(ListVersionsOptions, CampaignVersionVariantOptions):
    pass


CampaignVersionPage = DocumentVersionPage
CampaignVersion = DocumentVersion
CampaignVersionDetail = DocumentVersionDetail
CreateCampaignVersionOptions = CreateVersionOptions
UpdateCampaignVersionOptions = UpdateVersionOptions


class TemplateStats(TypedDict):
    sent: int
    opened: int
    clicked: int


class UsedCampaign(TypedDict):
    id: str
    name: str


class UsedIn(TypedDict):
    count: int
    first: UsedCampaign | None


TemplateListItem = TypedDict(
    "TemplateListItem",
    {
        "id": str,
        "name": str,
        "alias": str | None,
        "from": str,
        "subject": str,
        "preheader": str,
        "stats": TemplateStats,
        "used_in": UsedIn,
        "created_at": str,
        "updated_at": str,
    },
)


class TemplatePage(TypedDict):
    data: list[TemplateListItem]
    next_cursor: str | None
    prev_cursor: str | None


class ListTemplatesOptions(TypedDict, total=False):
    query: str
    sort: TemplateSort
    direction: SortDirection
    after: str | None
    before: str | None
    per_page: int


_TemplateFields = TypedDict(
    "_TemplateFields",
    {
        "alias": str | None,
        "from": str | None,
        "reply_to": str | None,
        "subject": str | None,
        "preheader": str | None,
        "editor": EmailEditor | None,
        "html": str | None,
        "text": str | None,
        "content": dict[str, Any] | None,
    },
    total=False,
)


class UpdateTemplateOptions(_TemplateFields, total=False):
    name: str | None


class _CreateTemplateRequired(_TemplateFields):
    name: str


class CreateTemplateOptions(_CreateTemplateRequired, total=False):
    starter_id: str | None


Template = TypedDict(
    "Template",
    {
        "id": str,
        "name": str,
        "alias": str | None,
        "from": str,
        "reply_to": str | None,
        "subject": str,
        "preheader": str,
        "editor": EmailEditor,
        "html": str,
        "text": str,
        "text_mode": TextMode,
        "published_version_id": str | None,
        "has_unpublished_changes": bool,
        "created_at": str,
        "updated_at": str,
        "etag": str,
    },
)
DeleteTemplateResponse = StatusOk
ListTemplateVersionsOptions = ListVersionsOptions
TemplateVersionPage = DocumentVersionPage
TemplateVersion = DocumentVersion
TemplateVersionDetail = DocumentVersionDetail
CreateTemplateVersionOptions = CreateVersionOptions
UpdateTemplateVersionOptions = UpdateVersionOptions


class ListDomainsOptions(TypedDict, total=False):
    after: str | None
    before: str | None
    per_page: int


class DomainListItem(TypedDict):
    id: str
    name: str
    status: DomainStatus
    pending_record_kinds: list[RecordKind]
    region: str
    is_default: bool
    open_tracking: bool
    click_tracking: bool
    sent_last_30_days: int
    receiving_enabled: bool
    receiving_host: str | None
    receiving_mx: str | None
    receiving_status: DomainStatus
    verified_at: str | None
    created_at: str


class DomainPage(TypedDict):
    data: list[DomainListItem]
    next_cursor: str | None
    prev_cursor: str | None


class _CreateDomainRequired(TypedDict):
    name: str


class CreateDomainOptions(_CreateDomainRequired, total=False):
    region: str | None
    return_path: str | None


class DomainReceiving(TypedDict):
    host: str
    mx: str
    shared_address: str | None


class Domain(TypedDict):
    id: str
    name: str
    mail_from_domain: str
    status: DomainStatus
    records: list[DomainRecord]
    region: str
    tls_policy: str
    receiving_enabled: bool
    receiving_target: str
    receiving_status: DomainStatus
    receiving_found_mx: str | None
    receiving_checked_at: str | None
    receiving_verified_at: str | None
    open_tracking: bool
    click_tracking: bool
    tracking_domain: str | None
    tracking_status: TrackingStatus
    tracking_records: list[DomainRecord]
    tracking_verified_at: str | None
    mailing_address: str | None
    verified_at: str | None
    created_at: str
    updated_at: str
    sent_last_30_days: int
    bounced_last_30_days: int
    is_default: bool
    receiving: DomainReceiving


DeleteDomainResponse = StatusOk


class ListImagesOptions(TypedDict, total=False):
    query: str
    type: ImageType
    direction: SortDirection
    after: str | None
    before: str | None
    per_page: int


class _UploadImageRequired(TypedDict):
    file: bytes


class UploadImageOptions(_UploadImageRequired, total=False):
    file_name: str


class CreateImageUploadUrlOptions(TypedDict):
    content_type: ImageContentType
    size: int


class ImageUploadTarget(TypedDict):
    upload_url: str
    key: str


class _AddImageRequired(TypedDict):
    key: str


class AddImageOptions(_AddImageRequired, total=False):
    file_name: str | None


class Image(TypedDict):
    id: str
    file_name: str
    url: str | None
    content_type: str
    size_bytes: int
    width: int
    height: int
    creator_name: str | None
    created_at: str


class ImagePage(TypedDict):
    data: list[Image]
    total: int
    next_cursor: str | None
    prev_cursor: str | None


DeleteImageResponse = StatusOk


class RuleWindow(TypedDict):
    count: float
    days: float


class RuleReference(TypedDict):
    ref: str


RuleValue = str | float | bool | list[str] | list[float] | RuleWindow | RuleReference
ConditionValue = RuleValue


class _RuleRequired(TypedDict):
    field: str
    operator: Operator


class Rule(_RuleRequired, total=False):
    value: RuleValue
    filter: "Conditions | None"


class Conditions(TypedDict):
    match: Match
    rules: "list[Condition]"


Condition = Conditions | Rule


class _SegmentRuleRequired(TypedDict):
    field: str
    operator: SegmentOperator


class SegmentRule(_SegmentRuleRequired, total=False):
    value: RuleValue
    filter: "SegmentConditions | None"


class SegmentConditions(TypedDict):
    match: Match
    rules: "list[SegmentCondition]"


SegmentCondition = SegmentConditions | SegmentRule


class ListSegmentsOptions(TypedDict, total=False):
    type: SegmentType
    query: str
    sort: SegmentSort
    direction: SortDirection
    after: str | None
    before: str | None
    per_page: int


class SegmentListItem(TypedDict):
    id: str
    name: str
    alias: str | None
    description: str | None
    type: SegmentType
    contact_count: int | None
    counted_at: str | None
    created_at: str
    updated_at: str


class SegmentPage(TypedDict):
    data: list[SegmentListItem]
    total: int
    next_cursor: str | None
    prev_cursor: str | None


class _CreateSegmentRequired(TypedDict):
    name: str
    type: SegmentType


class CreateSegmentOptions(_CreateSegmentRequired, total=False):
    alias: str | None
    description: str | None
    conditions: SegmentConditions | None


class Segment(SegmentListItem):
    conditions: SegmentConditions | None


class UpdateSegmentOptions(TypedDict, total=False):
    name: str | None
    alias: str | None
    description: str | None
    conditions: SegmentConditions | None


DeleteSegmentResponse = StatusOk


class ListSegmentMembersOptions(TypedDict, total=False):
    query: str
    after: str | None
    before: str | None
    per_page: int


class SegmentMember(TypedDict):
    id: str
    email: str
    first_name: str | None
    last_name: str | None
    status: ContactStatus
    joined_at: str


class SegmentMemberPage(TypedDict):
    data: list[SegmentMember]
    next_cursor: str | None
    prev_cursor: str | None


class SegmentMembersOptions(TypedDict):
    contact_ids: list[str]


class AddSegmentMembersResponse(TypedDict):
    added: int


class RemoveSegmentMembersResponse(TypedDict):
    removed: int


class ListTopicsOptions(TypedDict, total=False):
    after: str | None
    before: str | None
    per_page: int


class TopicCounts(TypedDict):
    subscribed: int
    pending: int
    unsubscribed: int


class Topic(TypedDict):
    id: str
    brand_id: str | None
    name: str
    alias: str | None
    description: str | None
    default_subscribed: bool
    visibility: TopicVisibility
    double_opt_in: bool
    form_enabled: bool
    sender_name: str | None
    sender_email: str | None
    redirect_url: str | None
    is_default: bool
    counts: TopicCounts
    created_at: str
    updated_at: str


class TopicPage(TypedDict):
    data: list[Topic]
    next_cursor: str | None
    prev_cursor: str | None


class _TopicFields(TypedDict, total=False):
    alias: str | None
    description: str | None
    default_subscribed: bool | None
    visibility: TopicVisibility | None
    double_opt_in: bool | None
    form_enabled: bool | None
    sender_name: str | None
    sender_email: str | None
    redirect_url: str | None
    brand_id: str | None


class CreateTopicOptions(_TopicFields):
    name: str


class UpdateTopicOptions(_TopicFields, total=False):
    name: str | None


DeleteTopicResponse = StatusOk


class ListBrandsOptions(TypedDict, total=False):
    after: str | None
    before: str | None
    per_page: int


class Brand(TypedDict):
    id: str
    name: str
    slug: str
    logo_url: str | None
    is_default: bool
    default_topic_id: str | None
    topic_count: int
    created_at: str
    updated_at: str


class BrandPage(TypedDict):
    data: list[Brand]
    next_cursor: str | None
    prev_cursor: str | None


class CreateBrandOptions(TypedDict):
    name: str


UpdateBrandOptions = CreateBrandOptions
DeleteBrandResponse = StatusOk


class ListInboxesOptions(TypedDict, total=False):
    search: str
    after: str | None
    before: str | None
    per_page: int


class InboxWebhookEndpoint(TypedDict):
    id: str
    name: str | None
    url: str | None


InboxForwardApprover = Named
InboxPausedBy = Named


class InboxStats(TypedDict):
    received: int
    failed: int
    held: int
    last_message_at: str | None
    received_last_day: int
    delivered_last_day: int
    spam_last_day: int
    avg_delivery_ms: int | None


class Inbox(TypedDict):
    id: str
    name: str
    local_part: str
    domain_id: str | None
    address: str
    host: str
    destination: InboxDestination
    webhook_endpoint: InboxWebhookEndpoint | None
    forward_to: str | None
    forward_status: InboxForwardStatus | None
    forward_approver: InboxForwardApprover | None
    status: InboxStatus
    paused_at: str | None
    paused_by: InboxPausedBy | None
    stats: InboxStats
    created_at: str
    updated_at: str


class InboxPage(TypedDict):
    data: list[Inbox]
    total: int
    next_cursor: str | None
    prev_cursor: str | None


class _InboxFields(TypedDict, total=False):
    domain_id: str | None
    webhook_endpoint_id: str | None
    forward_to: str | None


class CreateInboxOptions(_InboxFields):
    name: str
    local_part: str
    destination: InboxDestination


class UpdateInboxOptions(_InboxFields, total=False):
    name: str | None
    local_part: str | None
    destination: InboxDestination | None
    paused: bool | None


DeleteInboxResponse = StatusOk
SendInboxTestResponse = StatusOk

_StatsRange = TypedDict("_StatsRange", {"from": str, "to": str})


class InboundStatsOptions(_StatsRange, total=False):
    tz: str
    inbox_id: str
    compare: bool


class InboundStatTotals(TypedDict):
    received: int
    delivered: int
    webhook: int
    api: int
    forwarded: int
    spam: int
    virus: int
    auth_failed: int
    failed: int
    rejected: int
    active_inboxes: int


class InboundDailyStat(InboundStatTotals):
    day: str


class InboundPreviousStats(_StatsRange):
    stats: list[InboundDailyStat]
    total: InboundStatTotals


class InboundStatsReport(InboundPreviousStats):
    tz: str
    previous: InboundPreviousStats | None
    refreshed_at: str


class ListMessagesOptions(TypedDict, total=False):
    status: str
    inbox_id: str
    search: str
    tag: str
    direction: SortDirection
    after: str | None
    before: str | None
    per_page: int


class InboundSender(TypedDict):
    email: str
    name: str | None


InboundMessage = TypedDict(
    "InboundMessage",
    {
        "id": str,
        "inbox_id": str | None,
        "inbox_name": str | None,
        "recipient": str,
        "from": InboundSender,
        "subject": str,
        "preview": str,
        "status": InboundMessageStatus,
        "status_reason": InboundStatusReason | None,
        "tags": list[str],
        "thread_id": str | None,
        "attachment_count": int,
        "size": int,
        "received_at": str,
    },
)


class InboundMessagePage(TypedDict):
    data: list[InboundMessage]
    total: int
    next_cursor: str | None
    prev_cursor: str | None


class InboundHeader(TypedDict):
    name: str
    value: str


InboundAuthentication = InboundAuthenticationData


class InboundAttachment(InboundAttachmentData):
    blocked: bool


class InboundDelivery(TypedDict):
    endpoint_id: str
    endpoint_name: str | None
    url: str | None
    status: InboundDeliveryStatus
    response_status: int | None
    duration_ms: int | None
    attempts: int
    next_attempt_at: str | None
    last_attempt_at: str | None


class InboundForward(TypedDict):
    email_id: str
    to: str | None
    sent_at: str | None


class InboundMessageDetail(InboundMessage):
    to: list[str]
    cc: list[str]
    reply_to: list[str]
    message_id: str | None
    in_reply_to: str | None
    references: list[str]
    text: str | None
    html: str | None
    reply_text: str | None
    headers: list[InboundHeader]
    authentication: InboundAuthentication
    spam: InboundVerdict | None
    virus: InboundVerdict | None
    attachments: list[InboundAttachment]
    deliveries: list[InboundDelivery]
    forward: InboundForward | None
    previous_id: str | None
    next_id: str | None


class UpdateMessageOptions(TypedDict, total=False):
    add_tags: list[str]
    remove_tags: list[str]


_ReplyMessageRequired = TypedDict("_ReplyMessageRequired", {"from": str})


class ReplyMessageOptions(_ReplyMessageRequired, total=False):
    text: str | None
    html: str | None
    reply_all: bool


ReplyMessageResponse = SendEmailResponse


class InboundThreadEvent(TypedDict):
    kind: InboundThreadEventKind
    at: str
    message_id: str | None
    email_id: str | None
    name: str | None
    address: str | None
    recipient: str | None
    text: str | None
    attachments: list[str]
    status: str | None
    source: str | None


class InboundThreadTimeline(TypedDict):
    data: list[InboundThreadEvent]


class ListMessageTagsOptions(TypedDict, total=False):
    search: str


class DownloadLink(TypedDict):
    url: str


class InboundTagList(TypedDict):
    data: list[str]


class ListNotesOptions(TypedDict, total=False):
    after: str | None
    before: str | None
    per_page: int


class InboundNoteAuthor(TypedDict):
    id: str
    name: str
    email: str


InboundNoteKey = Named


class InboundNote(TypedDict):
    id: str
    body: str
    author: InboundNoteAuthor | None
    api_key: InboundNoteKey | None
    created_at: str
    updated_at: str


class InboundNotePage(TypedDict):
    data: list[InboundNote]
    total: int
    next_cursor: str | None
    prev_cursor: str | None


class CreateNoteOptions(TypedDict):
    body: str


UpdateNoteOptions = CreateNoteOptions
DeleteNoteResponse = StatusOk


class ListThreadsOptions(TypedDict, total=False):
    inbox_id: str
    after: str | None
    before: str | None
    per_page: int


class InboundThread(TypedDict):
    id: str
    inbox_id: str | None
    subject: str
    message_count: int
    last_message_at: str
    created_at: str


class InboundThreadPage(TypedDict):
    data: list[InboundThread]
    total: int
    next_cursor: str | None
    prev_cursor: str | None


InboundThreadMessage = TypedDict(
    "InboundThreadMessage",
    {
        "kind": InboundThreadMessageKind,
        "id": str,
        "from": InboundSender,
        "to": list[str],
        "subject": str,
        "text": str | None,
        "status": str,
        "at": str,
    },
)


class InboundThreadDetail(InboundThread):
    messages: list[InboundThreadMessage]


class _AutomationEventTriggerRequired(TypedDict):
    type: Literal["event"]
    event: str


class AutomationEventTrigger(_AutomationEventTriggerRequired, total=False):
    conditions: Conditions | None


class AutomationTopicSubscribedTrigger(TypedDict):
    type: Literal["topic_subscribed"]
    topic_id: str


class AutomationSegmentAddedTrigger(TypedDict):
    type: Literal["segment_added"]
    segment_id: str


class AutomationSegmentMatchedTrigger(TypedDict):
    type: Literal["segment_matched"]
    segment_id: str


class _AutomationDatePropertyTriggerRequired(TypedDict):
    type: Literal["date_property"]
    property: str
    time: str
    time_zone: str


class AutomationDatePropertyTrigger(_AutomationDatePropertyTriggerRequired, total=False):
    offset_days: int
    yearly: bool


AutomationTrigger = (
    AutomationEventTrigger
    | AutomationTopicSubscribedTrigger
    | AutomationSegmentAddedTrigger
    | AutomationSegmentMatchedTrigger
    | AutomationDatePropertyTrigger
)


class AutomationWaitWindow(TypedDict):
    days: list[AutomationWaitDay]
    start: str
    end: str
    time_zone: str


class _AutomationWaitPathRequired(TypedDict):
    event: str
    next: str | None


class AutomationWaitPath(_AutomationWaitPathRequired, total=False):
    name: str | None
    conditions: Conditions | None


class _AutomationCheckPathRequired(TypedDict):
    conditions: Conditions
    next: str | None


class AutomationCheckPath(_AutomationCheckPathRequired, total=False):
    name: str | None


class _AutomationSplitPathRequired(TypedDict):
    percent: int
    next: str | None


class AutomationSplitPath(_AutomationSplitPathRequired, total=False):
    name: str | None


AutomationSendEmailStep = TypedDict(
    "AutomationSendEmailStep",
    {
        "id": str,
        "type": Literal["send_email"],
        "template_id": str | None,
        "from": str,
        "subject": str,
        "next": str | None,
    },
)


class _AutomationWaitStepRequired(TypedDict):
    id: str
    type: Literal["wait"]
    amount: int
    unit: AutomationWaitUnit
    next: str | None


class AutomationWaitStep(_AutomationWaitStepRequired, total=False):
    window: AutomationWaitWindow | None


class _AutomationWaitForEventStepRequired(TypedDict):
    id: str
    type: Literal["wait_for_event"]
    paths: list[AutomationWaitPath]
    timeout_amount: int
    timeout_unit: AutomationWaitUnit


class AutomationWaitForEventStep(_AutomationWaitForEventStepRequired, total=False):
    on_timeout: AutomationTimeoutAction
    timeout_next: str | None


class AutomationCheckIfStep(TypedDict):
    id: str
    type: Literal["check_if"]
    paths: list[AutomationCheckPath]
    no: str | None


class AutomationRandomSplitStep(TypedDict):
    id: str
    type: Literal["random_split"]
    paths: list[AutomationSplitPath]


class AutomationUpdateContactStep(TypedDict):
    id: str
    type: Literal["update_contact"]
    field: str
    value: str
    next: str | None


class AutomationUpdateTopicStep(TypedDict):
    id: str
    type: Literal["update_topic"]
    action: AutomationTopicAction
    topic_id: str | None
    next: str | None


class AutomationUpdateSegmentStep(TypedDict):
    id: str
    type: Literal["update_segment"]
    action: AutomationSegmentAction
    segment_id: str | None
    next: str | None


class _AutomationTrackEventStepRequired(TypedDict):
    id: str
    type: Literal["track_event"]
    event: str
    next: str | None


class AutomationTrackEventStep(_AutomationTrackEventStepRequired, total=False):
    data: dict[str, str]


AutomationStep = (
    AutomationSendEmailStep
    | AutomationWaitStep
    | AutomationWaitForEventStep
    | AutomationCheckIfStep
    | AutomationRandomSplitStep
    | AutomationUpdateContactStep
    | AutomationUpdateTopicStep
    | AutomationUpdateSegmentStep
    | AutomationTrackEventStep
)


class _AutomationExitEventRequired(TypedDict):
    event: str


class AutomationExitEvent(_AutomationExitEventRequired, total=False):
    conditions: Conditions | None


class AutomationExit(TypedDict, total=False):
    events: list[AutomationExitEvent]
    conditions: Conditions | None


class ListAutomationsOptions(TypedDict, total=False):
    query: str
    status: str
    sort: str
    direction: SortDirection
    after: str | None
    before: str | None
    per_page: int


class AutomationListItem(TypedDict):
    id: str
    name: str
    description: str | None
    status: AutomationState
    trigger: AutomationTrigger | None
    entered_count: int
    active_count: int
    sent_count: int
    turned_on_at: str | None
    created_at: str
    updated_at: str
    trigger_label: str | None


class AutomationPage(TypedDict):
    data: list[AutomationListItem]
    next_cursor: str | None
    prev_cursor: str | None


class Automation(TypedDict):
    id: str
    workspace_id: str
    name: str
    description: str | None
    status: AutomationState
    trigger: AutomationTrigger | None
    steps: dict[str, AutomationStep]
    first_step_id: str | None
    exit: AutomationExit | None
    allow_reentry: bool
    entered_count: int
    active_count: int
    completed_count: int
    exited_count: int
    sent_count: int
    creator_id: str
    turned_on_at: str | None
    created_at: str
    updated_at: str


AutomationTemplate = TypedDict(
    "AutomationTemplate",
    {
        "id": str,
        "name": str,
        "subject": str,
        "from": str,
        "preheader": str,
    },
)


class AutomationSegment(TypedDict):
    id: str
    name: str
    type: SegmentType


class AutomationStepStats(TypedDict):
    waiting: int
    sent: int
    opened: int
    clicked: int
    unsubscribed: int
    yes: int
    no: int
    paths: list[int]


class AutomationProblem(TypedDict):
    step_id: str | None
    message: str


class AutomationDetail(Automation):
    trigger_label: str | None
    templates: list[AutomationTemplate]
    segments: list[AutomationSegment]
    step_stats: dict[str, AutomationStepStats]
    problems: list[AutomationProblem]
    etag: str


class _CreateAutomationOptionsRequired(TypedDict):
    name: str


class CreateAutomationOptions(_CreateAutomationOptionsRequired, total=False):
    description: str | None
    trigger: AutomationTrigger | None
    steps: dict[str, AutomationStep]
    first_step_id: str | None
    exit: AutomationExit | None
    allow_reentry: bool


class UpdateAutomationOptions(TypedDict, total=False):
    name: str
    description: str | None
    trigger: AutomationTrigger | None
    steps: dict[str, AutomationStep]
    first_step_id: str | None
    exit: AutomationExit | None
    allow_reentry: bool
    exit_waiting_contacts: bool


DeleteAutomationResponse = StatusOk


class UpdateAutomationStatusOptions(TypedDict):
    status: AutomationStatus


class ListApiKeysOptions(TypedDict, total=False):
    query: str
    after: str | None
    before: str | None
    per_page: int


class ApiKeyListItem(TypedDict):
    id: str
    name: str
    created_at: str
    last_used_at: str | None
    status: ApiKeyStatus
    permission: ApiKeyPermission
    scopes: list[ApiKeyScope]
    domain_id: str | None
    domain_name: str | None
    expires_at: str | None


class ApiKeyPage(TypedDict):
    data: list[ApiKeyListItem]
    total: int
    next_cursor: str | None
    prev_cursor: str | None


class ApiKeyRecentEmail(TypedDict):
    id: str
    to: list[str]
    subject: str
    status: EmailStatus
    created_at: str


class ApiKeyRecentRequest(TypedDict):
    request_id: str
    method: str
    path: str
    status: int
    duration_ms: int
    ip_address: str
    occurred_at: str


class ApiKey(ApiKeyListItem):
    ip_allowlist: list[str]
    allowed_events: list[str]
    creator_name: str | None
    previous_expires_at: str | None
    sent_last_30_days: int
    delivered_last_30_days: int
    bounced_last_30_days: int
    requests_last_30_days: int
    errors_last_30_days: int
    requests_per_second: int
    recent_emails: list[ApiKeyRecentEmail]
    recent_requests: list[ApiKeyRecentRequest]


class _CreateApiKeyRequired(TypedDict):
    name: str


class CreateApiKeyOptions(_CreateApiKeyRequired, total=False):
    permission: ApiKeyPermission
    scopes: list[ApiKeyScope]
    allowed_events: list[str]
    domain_id: str | None
    expires_in: str
    ip_allowlist: list[str]


class CreateApiKeyResponse(TypedDict):
    id: str
    workspace_id: str
    creator_id: str
    name: str
    token: str
    status: ApiKeyStatus
    permission: ApiKeyPermission
    scopes: list[ApiKeyScope]
    domain_id: str | None
    ip_allowlist: list[str]
    allowed_events: list[str]
    signing_secret: str | None
    expires_at: str | None
    previous_expires_at: str | None
    last_used_at: str | None
    created_at: str
    updated_at: str


class RollApiKeyOptions(TypedDict, total=False):
    old_key_expires_in: str


class RollApiKeyResponse(TypedDict):
    id: str
    name: str
    token: str
    previous_expires_at: str | None
    signing_secret: str | None


DeleteApiKeyResponse = StatusOk


class CreateContactImportUploadUrlOptions(TypedDict):
    content_type: str
    size: int


ContactImportUploadTarget = ImageUploadTarget


class _CreateContactImportRequired(TypedDict):
    file_key: str
    file_name: str
    total_rows: int
    mapping: dict[str, str | None]


class CreateContactImportOptions(_CreateContactImportRequired, total=False):
    segment_id: str | None
    topic_id: str | None
    topic_consent: bool | None


class ContactImportError(TypedDict):
    row: int
    email: str
    reason: str


class ContactImport(TypedDict):
    id: str
    workspace_id: str
    file_name: str
    file_key: str | None
    mapping: dict[str, str | None]
    status: str
    total_rows: int
    processed_rows: int
    created_count: int
    updated_count: int
    skipped_count: int
    errors: list[ContactImportError]
    creator_id: str
    completed_at: str | None
    created_at: str
    updated_at: str
    segment_id: str | None
    topic_id: str | None


class ContactProperty(TypedDict):
    id: str
    workspace_id: str
    key: str
    label: str
    type: ContactPropertyType
    options: list[str] | None
    created_at: str
    updated_at: str


class ContactExportFilters(TypedDict, total=False):
    status: ContactStatus | None
    segment_id: str | None
    query: str | None


class EmailExportFilters(TypedDict, total=False):
    query: str | None
    status: str | None
    status_op: str
    source: EmailSource | None
    sent_after: str | None
    sent_before: str | None
    sort: str
    direction: str
    format: str
    ids: list[str] | None


class SuppressionExportFilters(TypedDict, total=False):
    reason: str | None
    query: str | None


class LogExportFilters(TypedDict, total=False):
    outcome: str | None
    api_key_id: str | None
    query: str | None


class AuditExportFilters(TypedDict, total=False):
    category: str | None
    query: str | None


class WebhookExportFilters(TypedDict, total=False):
    endpoint_id: str | None
    event_type: str | None
    query: str | None
    outcome: str | None


AnalyticsExportFilters = TypedDict(
    "AnalyticsExportFilters",
    {
        "from": str,
        "to": str,
        "timezone": str,
        "domain_ids": list[str] | None,
        "email_kind": str | None,
        "email_source": str | None,
    },
    total=False,
)


class MessageExportFilters(TypedDict, total=False):
    status: str | None
    inbox_id: str | None
    search: str | None
    tag: str | None


class ContactsExportOptions(TypedDict):
    kind: Literal["contacts"]
    filters: ContactExportFilters


class EmailsExportOptions(TypedDict):
    kind: Literal["emails"]
    filters: EmailExportFilters


class SuppressionsExportOptions(TypedDict):
    kind: Literal["suppressions"]
    filters: SuppressionExportFilters


class LogsExportOptions(TypedDict):
    kind: Literal["logs"]
    filters: LogExportFilters


class AuditEventsExportOptions(TypedDict):
    kind: Literal["audit_events"]
    filters: AuditExportFilters


class WebhookDeliveriesExportOptions(TypedDict):
    kind: Literal["webhook_deliveries"]
    filters: WebhookExportFilters


class AnalyticsExportOptions(TypedDict):
    kind: Literal["analytics"]
    filters: AnalyticsExportFilters


class MessagesExportOptions(TypedDict):
    kind: Literal["messages"]
    filters: MessageExportFilters


CreateExportOptions = (
    ContactsExportOptions
    | EmailsExportOptions
    | SuppressionsExportOptions
    | LogsExportOptions
    | AuditEventsExportOptions
    | WebhookDeliveriesExportOptions
    | AnalyticsExportOptions
    | MessagesExportOptions
)


class Export(TypedDict):
    id: str
    kind: str
    status: str
    file_name: str
    row_count: int
    error: str | None
    created_at: str
    completed_at: str | None
    download_url: str | None


class ListLogsOptions(TypedDict, total=False):
    outcome: LogOutcome
    api_key_id: str
    query: str
    direction: SortDirection
    after: str | None
    before: str | None
    per_page: int


class _LogFields(TypedDict):
    request_id: str
    method: str
    path: str
    status: int
    summary: str
    api_key_id: str
    occurred_at: str
    duration_ms: int
    api_key_name: str | None
    caller_kind: CallerKind | None


class LogListItem(_LogFields):
    error_name: str
    error_message: str


class LogPage(TypedDict):
    data: list[LogListItem]
    next_cursor: str | None
    prev_cursor: str | None


class Log(_LogFields):
    resource_id: str
    request_body: str
    response_body: str
    response_size: int
    ip_address: str


class GetStatsOptions(_StatsRange, total=False):
    tz: str
    domain_ids: str
    kind: str
    source: str
    compare: bool


class StatTotals(TypedDict):
    sent: int
    delivered: int
    opened: int
    clicked: int
    bounced: int
    soft_bounced: int
    complained: int
    unsubscribed: int


class DailyStat(StatTotals):
    day: str


class PreviousStats(_StatsRange):
    stats: list[DailyStat]
    total: StatTotals


class DomainSent(TypedDict):
    domain_id: str
    sent: int


class LinkClicks(TypedDict):
    url: str
    clicks: int


class StatsReport(PreviousStats):
    tz: str
    previous: PreviousStats | None
    domains: list[DomainSent]
    links: list[LinkClicks]
    sources: dict[str, int]
    refreshed_at: str


class ListSuppressionsOptions(TypedDict, total=False):
    reason: SuppressionReason
    query: str
    sort: str
    direction: SortDirection
    after: str | None
    before: str | None
    per_page: int


class Suppression(TypedDict):
    id: str
    email: str
    reason: SuppressionReason
    scope: SuppressionScope
    expires_at: str | None
    details: str | None
    source: SuppressionSource | None
    creator_name: str | None
    source_email_id: str | None
    created_at: str


class SuppressionPage(TypedDict):
    data: list[Suppression]
    next_cursor: str | None
    prev_cursor: str | None


class CreateSuppressionsOptions(TypedDict):
    emails: list[str]


class CreateSuppressionsResponse(TypedDict):
    added: int
    skipped: int


DeleteSuppressionResponse = StatusOk


class ListBlockedPatternsOptions(TypedDict, total=False):
    query: str
    sort: BlockedPatternSort
    direction: SortDirection
    after: str | None
    before: str | None
    per_page: int


class BlockedPattern(TypedDict):
    id: str
    pattern: str
    description: str | None
    creator_name: str | None
    created_at: str
    updated_at: str


class BlockedPatternPage(TypedDict):
    data: list[BlockedPattern]
    next_cursor: str | None
    prev_cursor: str | None


class UpdateBlockedPatternOptions(TypedDict, total=False):
    description: str | None


class CreateBlockedPatternOptions(UpdateBlockedPatternOptions):
    pattern: str


DeleteBlockedPatternResponse = StatusOk
