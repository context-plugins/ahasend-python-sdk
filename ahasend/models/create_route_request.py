from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class CreateRouteRequest(SdkBaseModel):
    name: str
    """Route name"""

    url: str
    """Webhook URL for the route"""

    recipient: str
    """Recipient filter"""

    attachments: bool = False
    """Whether to include attachments in webhooks"""

    headers: bool = False
    """Whether to include headers in webhooks"""

    group_by_message_id: bool = False
    """Whether to group by message ID"""

    strip_replies: bool = False
    """Whether to strip reply content"""

    enabled: bool = True
    """Whether the route is enabled"""


class CreateRouteRequestDict(TypedDict):
    name: str
    url: str
    recipient: str
    attachments: NotRequired[bool]
    headers: NotRequired[bool]
    group_by_message_id: NotRequired[bool]
    strip_replies: NotRequired[bool]
    enabled: NotRequired[bool]
