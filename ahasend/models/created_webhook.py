from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.scope_aha_send_api_v2_webhooks_api import ScopeAhaSendApiV2WebhooksApiOrStr


class CreatedWebhook(SdkBaseModel):
    object_: Literal["webhook"] = Field(default="webhook", alias="object")
    """Object type identifier"""

    id: UUID
    """Unique identifier for the webhook"""

    created_at: RFC3339DateTime
    """When the webhook was created"""

    updated_at: RFC3339DateTime
    """When the webhook was last updated"""

    name: str
    """Webhook name"""

    url: str
    """Webhook URL"""

    enabled: bool
    """Whether the webhook is enabled"""

    on_reception: bool
    """Trigger on message reception"""

    on_delivered: bool
    """Trigger on message delivery"""

    on_transient_error: bool
    """Trigger on transient errors"""

    on_failed: bool
    """Trigger on permanent failures"""

    on_bounced: bool
    """Trigger on bounces"""

    on_suppressed: bool
    """Trigger on suppressions"""

    on_opened: bool
    """Trigger on opens"""

    on_clicked: bool
    """Trigger on clicks"""

    on_suppression_created: bool
    """Trigger on suppression creation"""

    on_dns_error: bool
    """Trigger on DNS errors"""

    scope: ScopeAhaSendApiV2WebhooksApiOrStr
    """Webhook scope"""

    domains: list[str]
    """Domains this webhook applies to. Always present; global webhooks return an empty array."""

    success_count: int
    """Number of successful calls"""

    error_count: int
    """Number of unsuccessful calls"""

    errors_since_last_success: int
    """Number of consecutive failed calls. Reset to zero by the next successful call."""

    last_request_at: RFC3339DateTime | None
    """When the webhook was last called"""

    secret: str
    """Webhook signing secret. Returned only when the webhook is created."""


class CreatedWebhookDict(TypedDict):
    object_: Literal["webhook"]
    id: UUID
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    name: str
    url: str
    enabled: bool
    on_reception: bool
    on_delivered: bool
    on_transient_error: bool
    on_failed: bool
    on_bounced: bool
    on_suppressed: bool
    on_opened: bool
    on_clicked: bool
    on_suppression_created: bool
    on_dns_error: bool
    scope: ScopeAhaSendApiV2WebhooksApiOrStr
    domains: list[str]
    success_count: int
    error_count: int
    errors_since_last_success: int
    last_request_at: RFC3339DateTime | None
    secret: str
