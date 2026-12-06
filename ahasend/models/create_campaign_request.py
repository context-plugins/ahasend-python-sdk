from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, EmailStr, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.template_editor_create_campaign_request import TemplateEditorCreateCampaignRequestOrStr
from .template_address_input import TemplateAddressInput, TemplateAddressInputDict
from .template_content_input_create_campaign_request import (
    TemplateContentInputCreateCampaignRequest,
    TemplateContentInputCreateCampaignRequestDict,
)


class CreateCampaignRequest(SdkBaseModel):
    """A new draft campaign. Every field but ``name`` can be set later with Update Campaign. The design comes from at
    most one source: an ``editor``, ``content``, both, or a ``template_id``. With none of them the campaign has no
    design yet."""

    model_config = ConfigDict(extra="forbid")

    name: str
    """Campaign name. Spaces around it are dropped."""

    subject: OptionalNullable[str] = UNSET
    """The subject line. Line breaks become spaces and spaces around it are dropped; an empty subject is no subject."""

    preheader: OptionalNullable[str] = UNSET
    """The preview text, cleaned as ``subject`` is."""

    from_: OptionalNullable[TemplateAddressInput] = Field(default=UNSET, alias="from")
    """The sender. ``email`` must be on a domain of this account with valid DNS. A paused domain is accepted here and
    refused when the campaign is sent."""

    reply_to: OptionalNullable[EmailStr] = UNSET
    """The reply-to address, an address only, without a display name."""

    list_ids: Optional[list[UUID]] = UNSET
    """The lists to send to, in order. A list named twice counts once. Each must be a list of this account."""

    editor: Optional[TemplateEditorCreateCampaignRequestOrStr] = UNSET
    """The editor of the design. Without ``content`` the campaign gets an empty design of this editor, which the
    dashboard's editor opens. With ``content``, it is required when the content holds neither ``mjml`` nor ``html``, and
    must agree with it otherwise. Not accepted with ``template_id``, whose editor the design keeps."""

    content: Optional[TemplateContentInputCreateCampaignRequest] = UNSET
    """The content of the design, by the rules of ``TemplateContentInput``. A campaign has no draft, so where those
    rules name the draft, they mean the campaign's design. Not accepted with ``template_id``."""

    template_id: Optional[UUID] = UNSET
    """A campaign template whose design the campaign copies. The copy is the campaign's own; later changes to the
    template do not reach it. A campaign template with no HTML is refused."""


class CreateCampaignRequestDict(TypedDict):
    name: str
    subject: NotRequired[str | None]
    preheader: NotRequired[str | None]
    from_: NotRequired[TemplateAddressInputDict | None]
    reply_to: NotRequired[EmailStr | None]
    list_ids: NotRequired[list[UUID]]
    editor: NotRequired[TemplateEditorCreateCampaignRequestOrStr]
    content: NotRequired[TemplateContentInputCreateCampaignRequestDict]
    template_id: NotRequired[UUID]
