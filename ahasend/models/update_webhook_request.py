from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .enums.scope_update_webhook_request import ScopeUpdateWebhookRequestOrStr


class UpdateWebhookRequest(SdkBaseModel):
    """Partial update. Omitted and null scalar fields leave their stored values unchanged. Domain transition rules
    depend on the webhook's existing scope and are described on ``domains``."""

    name: OptionalNullable[str] = UNSET
    """Webhook name"""

    url: OptionalNullable[str] = UNSET
    """Webhook URL"""

    enabled: OptionalNullable[bool] = UNSET
    """Whether the webhook is enabled"""

    on_reception: OptionalNullable[bool] = UNSET
    """Trigger on message reception"""

    on_delivered: OptionalNullable[bool] = UNSET
    """Trigger on message delivery"""

    on_transient_error: OptionalNullable[bool] = UNSET
    """Trigger on transient errors"""

    on_failed: OptionalNullable[bool] = UNSET
    """Trigger on permanent failures"""

    on_bounced: OptionalNullable[bool] = UNSET
    """Trigger on bounces"""

    on_suppressed: OptionalNullable[bool] = UNSET
    """Trigger on suppressions"""

    on_opened: OptionalNullable[bool] = UNSET
    """Trigger on opens"""

    on_clicked: OptionalNullable[bool] = UNSET
    """Trigger on clicks"""

    on_suppression_created: OptionalNullable[bool] = UNSET
    """Trigger on suppression creation"""

    on_dns_error: OptionalNullable[bool] = UNSET
    """Trigger on DNS errors"""

    scope: OptionalNullable[ScopeUpdateWebhookRequestOrStr] = UNSET
    """Webhook scope. Omit or send null to keep the current scope."""

    domains: OptionalNullable[list[str]] = UNSET
    """Omit or send null to leave domain associations unchanged. An array replaces associations when the resulting scope
    is ``scoped``; ``[]`` explicitly clears them. Changing a global webhook to ``scoped`` requires a non-empty array in
    the same request and otherwise returns HTTP 400. Changing to ``global`` clears all associations; supplied domains
    are ignored when the resulting scope is global."""


class UpdateWebhookRequestDict(TypedDict):
    name: NotRequired[str | None]
    url: NotRequired[str | None]
    enabled: NotRequired[bool | None]
    on_reception: NotRequired[bool | None]
    on_delivered: NotRequired[bool | None]
    on_transient_error: NotRequired[bool | None]
    on_failed: NotRequired[bool | None]
    on_bounced: NotRequired[bool | None]
    on_suppressed: NotRequired[bool | None]
    on_opened: NotRequired[bool | None]
    on_clicked: NotRequired[bool | None]
    on_suppression_created: NotRequired[bool | None]
    on_dns_error: NotRequired[bool | None]
    scope: NotRequired[ScopeUpdateWebhookRequestOrStr | None]
    domains: NotRequired[list[str] | None]
