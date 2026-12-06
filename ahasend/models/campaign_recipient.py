from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class CampaignRecipient(SdkBaseModel):
    """A recipient of a campaign."""

    object_: Literal["campaign_recipient"] = Field(default="campaign_recipient", alias="object")
    """Object type identifier"""

    contact_id: UUID
    """Contact ID"""

    email: str
    """The address the campaign sent to"""

    list_name: str
    """Name of the list the contact was sent to from"""

    status: str
    """The status, under the name the dashboard's report shows, as a key of ``by_status``"""

    bounce_classification: str | None
    """The bounce classification. Null when it has none."""

    bounce_reason: str | None
    """The bounce reason. Null when it has none."""

    bounce_message: str | None
    """The receiving server's bounce message. Null when it has none."""

    attempts: int
    """Delivery attempts"""

    created_at: RFC3339DateTime
    """When the recipient was added to the send"""

    updated_at: RFC3339DateTime
    """When the recipient last changed"""


class CampaignRecipientDict(TypedDict):
    object_: Literal["campaign_recipient"]
    contact_id: UUID
    email: str
    list_name: str
    status: str
    bounce_classification: str | None
    bounce_reason: str | None
    bounce_message: str | None
    attempts: int
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
