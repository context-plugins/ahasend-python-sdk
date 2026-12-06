from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import EmailStr, Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .address import Address, AddressDict
from .enums.campaign_status import CampaignStatusOrStr


class CampaignListItem(SdkBaseModel):
    """A campaign as List Campaigns returns it, without its lists, content and issues."""

    object_: Literal["campaign"] = Field(default="campaign", alias="object")
    """Object type identifier"""

    id: UUID
    """Campaign ID"""

    created_at: RFC3339DateTime
    """When the campaign was created"""

    updated_at: RFC3339DateTime
    """When the campaign's own fields last changed"""

    name: str
    """Campaign name, as it appears in the dashboard. Recipients do not see it."""

    subject: str | None
    """The subject line. Null until one is set."""

    preheader: str | None
    """The preview text, which most inboxes show after the subject. Null until one is set."""

    from_: Address | None = Field(alias="from")
    """The sender. Null until a complete sender is set, and when its domain was deleted. ``name`` is an empty string
    when the campaign has no sender name, so the object can be sent back as it is."""

    reply_to: EmailStr | None
    """The reply-to address. Null when none is set."""

    status: CampaignStatusOrStr
    """Where the campaign is in its life. Only a ``draft`` can be changed or deleted.

    - ``draft``: being prepared.
    - ``validating``: scheduled, and its lists are being checked.
    - ``waiting_for_review``: held for a review before it sends.
    - ``scheduled``: accepted, waiting for its send time.
    - ``sending``: sending now.
    - ``paused``: sending stopped for now; ``status_reason`` says why.
    - ``sent``: every message was sent.
    - ``canceled``: stopped before it finished; ``status_reason`` says why.
    - ``failed``: could not be sent; ``status_reason`` says why."""

    status_reason: str | None
    """Why the campaign is in its status, when there is a reason to give. Null otherwise."""

    send_at: RFC3339DateTime | None
    """When the campaign sends or sent, in UTC. Null until it is scheduled."""

    send_resumes_at: RFC3339DateTime | None
    """When a send that reached the account's daily marketing limit continues, in UTC. Null otherwise."""

    finished_at: RFC3339DateTime | None
    """When the send ended, in UTC. Null until then."""


class CampaignListItemDict(TypedDict):
    object_: Literal["campaign"]
    id: UUID
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    name: str
    subject: str | None
    preheader: str | None
    from_: AddressDict | None
    reply_to: EmailStr | None
    status: CampaignStatusOrStr
    status_reason: str | None
    send_at: RFC3339DateTime | None
    send_resumes_at: RFC3339DateTime | None
    finished_at: RFC3339DateTime | None
