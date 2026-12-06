from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class CreatedRoute(SdkBaseModel):
    object_: Literal["route"] = Field(default="route", alias="object")
    """Object type identifier"""

    id: UUID
    """Unique identifier for the route"""

    created_at: RFC3339DateTime
    """When the route was created"""

    updated_at: RFC3339DateTime
    """When the route was last updated"""

    name: str
    """Route name"""

    url: str
    """Webhook URL for the route"""

    recipient: str
    """Recipient filter; an empty string means no recipient filter"""

    attachments: bool
    """Whether to include attachments in route payload"""

    headers: bool
    """Whether to include headers in route payload"""

    group_by_message_id: bool
    """Whether to group by message ID"""

    strip_replies: bool
    """Whether to strip reply content"""

    enabled: bool
    """Whether the route is enabled"""

    success_count: int
    """Number of successful calls"""

    error_count: int
    """Number of unsuccessful calls"""

    errors_since_last_success: int
    """Number of consecutive failed calls. Reset to zero by the next successful call."""

    last_request_at: RFC3339DateTime | None
    """When the route was last called"""

    secret: str
    """Route signing secret. Returned only when the route is created."""


class CreatedRouteDict(TypedDict):
    object_: Literal["route"]
    id: UUID
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    name: str
    url: str
    recipient: str
    attachments: bool
    headers: bool
    group_by_message_id: bool
    strip_replies: bool
    enabled: bool
    success_count: int
    error_count: int
    errors_since_last_success: int
    last_request_at: RFC3339DateTime | None
    secret: str
