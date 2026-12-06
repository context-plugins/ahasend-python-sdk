from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .enums.scope_aha_send_api_v2_webhooks_api import ScopeAhaSendApiV2WebhooksApiOrStr


class CreateWebhookRequest(SdkBaseModel):
    name: str
    """Webhook name"""

    url: str
    """Webhook URL"""

    enabled: bool = True
    """Whether the webhook is enabled"""

    on_reception: bool = False
    """Trigger on message reception"""

    on_delivered: bool = False
    """Trigger on message delivery"""

    on_transient_error: bool = False
    """Trigger on transient errors"""

    on_failed: bool = False
    """Trigger on permanent failures"""

    on_bounced: bool = False
    """Trigger on bounces"""

    on_suppressed: bool = False
    """Trigger on suppressions"""

    on_opened: bool = False
    """Trigger on opens"""

    on_clicked: bool = False
    """Trigger on clicks"""

    on_suppression_created: bool = False
    """Trigger on suppression creation"""

    on_dns_error: bool = False
    """Trigger on DNS errors"""

    scope: ScopeAhaSendApiV2WebhooksApiOrStr
    """Webhook scope"""

    domains: OptionalNullable[list[str]] = UNSET
    """For ``scoped``, a non-empty array is required. For ``global``, this may be omitted, null, empty, or non-empty;
    supplied values are accepted but ignored."""


class CreateWebhookRequestDict(TypedDict):
    name: str
    url: str
    enabled: NotRequired[bool]
    on_reception: NotRequired[bool]
    on_delivered: NotRequired[bool]
    on_transient_error: NotRequired[bool]
    on_failed: NotRequired[bool]
    on_bounced: NotRequired[bool]
    on_suppressed: NotRequired[bool]
    on_opened: NotRequired[bool]
    on_clicked: NotRequired[bool]
    on_suppression_created: NotRequired[bool]
    on_dns_error: NotRequired[bool]
    scope: ScopeAhaSendApiV2WebhooksApiOrStr
    domains: NotRequired[list[str] | None]
