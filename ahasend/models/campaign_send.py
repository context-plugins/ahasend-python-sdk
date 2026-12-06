from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import EmailStr, Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .address import Address, AddressDict
from .campaign_issue import CampaignIssue, CampaignIssueDict
from .enums.campaign_status import CampaignStatusOrStr
from .enums.template_editor import TemplateEditorOrStr
from .template_content import TemplateContent, TemplateContentDict


class CampaignSend(SdkBaseModel):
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

    list_ids: list[UUID]
    """The lists the campaign sends to, in the order they were saved. A list that was deleted is left out."""

    editor: TemplateEditorOrStr | None
    """The editor of the campaign's design. Null while the campaign has no design."""

    content: TemplateContent | None
    """The content of the campaign's design. Null while it has no design, or its design has neither HTML nor text."""

    ready: bool | None
    """Whether the draft has no issue, so it can be sent. Null unless the campaign is a draft."""

    issues: list[CampaignIssue] | None
    """The reasons the draft cannot be sent yet, in a fixed order; empty when it is ready. Null unless the campaign is a
    draft."""

    warnings: list[str]
    """Things the send accepted but you should know, such as an account that cannot send right now while the campaign is
    sent later, or a design its view-in-browser page cannot show. Empty when there is none."""


class CampaignSendDict(TypedDict):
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
    list_ids: list[UUID]
    editor: TemplateEditorOrStr | None
    content: TemplateContentDict | None
    ready: bool | None
    issues: list[CampaignIssueDict] | None
    warnings: list[str]
