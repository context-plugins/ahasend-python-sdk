from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class UpdateRouteRequest(SdkBaseModel):
    name: OptionalNullable[str] = UNSET
    """Route name"""

    url: OptionalNullable[str] = UNSET
    """Webhook URL for the route"""

    recipient: OptionalNullable[str] = UNSET
    """Recipient filter"""

    attachments: OptionalNullable[bool] = UNSET
    """Whether to include attachments in webhooks"""

    headers: OptionalNullable[bool] = UNSET
    """Whether to include headers in webhooks"""

    group_by_message_id: OptionalNullable[bool] = UNSET
    """Whether to group by message ID"""

    strip_replies: OptionalNullable[bool] = UNSET
    """Whether to strip reply content"""

    enabled: OptionalNullable[bool] = UNSET
    """Whether the route is enabled"""


class UpdateRouteRequestDict(TypedDict):
    name: NotRequired[str | None]
    url: NotRequired[str | None]
    recipient: NotRequired[str | None]
    attachments: NotRequired[bool | None]
    headers: NotRequired[bool | None]
    group_by_message_id: NotRequired[bool | None]
    strip_replies: NotRequired[bool | None]
    enabled: NotRequired[bool | None]
