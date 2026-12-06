from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, EmailStr, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .template_address_input import TemplateAddressInput, TemplateAddressInputDict
from .template_content_input_update_campaign_request import (
    TemplateContentInputUpdateCampaignRequest,
    TemplateContentInputUpdateCampaignRequestDict,
)


class UpdateCampaignRequest(SdkBaseModel):
    """Changes to a draft campaign. A field left out is neither changed nor checked. The design's editor never
    changes."""

    model_config = ConfigDict(extra="forbid")

    name: Optional[str] = UNSET
    """Campaign name. Spaces around it are dropped."""

    subject: OptionalNullable[str] = UNSET
    """The subject line, cleaned as on create. Null clears it."""

    preheader: OptionalNullable[str] = UNSET
    """The preview text, cleaned as on create. Null clears it."""

    from_: OptionalNullable[TemplateAddressInput] = Field(default=UNSET, alias="from")
    """The sender, as on create. Null clears the sender; ``reply_to`` stays as it is."""

    reply_to: OptionalNullable[EmailStr] = UNSET
    """The reply-to address, as on create. Null clears it."""

    list_ids: Optional[list[UUID]] = UNSET
    """The lists to send to, which replace the campaign's lists, as on create."""

    content: Optional[TemplateContentInputUpdateCampaignRequest] = UNSET
    """The content of the design, by the rules of ``TemplateContentInput``, in the design's editor. For a ``simple``
    design, send only ``text``. A campaign with no design yet needs ``mjml`` or ``html``, which sets its editor."""


class UpdateCampaignRequestDict(TypedDict):
    name: NotRequired[str]
    subject: NotRequired[str | None]
    preheader: NotRequired[str | None]
    from_: NotRequired[TemplateAddressInputDict | None]
    reply_to: NotRequired[EmailStr | None]
    list_ids: NotRequired[list[UUID]]
    content: NotRequired[TemplateContentInputUpdateCampaignRequestDict]
