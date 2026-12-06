from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class SendCampaignRequest(SdkBaseModel):
    """When to send. Without ``send_at`` the campaign is sent now."""

    model_config = ConfigDict(extra="forbid")

    send_at: Optional[RFC3339DateTime] = UNSET
    """The time to send, in RFC 3339, at least 1 minute ahead. ``null`` is refused."""


class SendCampaignRequestDict(TypedDict):
    send_at: NotRequired[RFC3339DateTime]
