from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .template_content_input_update_campaign_template_request import (
    TemplateContentInputUpdateCampaignTemplateRequest,
    TemplateContentInputUpdateCampaignTemplateRequestDict,
)


class UpdateCampaignTemplateRequest(SdkBaseModel):
    """Changes to a campaign template. A field left out is not changed or checked. The editor never changes."""

    model_config = ConfigDict(extra="forbid")

    name: Optional[str] = UNSET
    """Campaign template name. Spaces around it are dropped."""

    content: Optional[TemplateContentInputUpdateCampaignTemplateRequest] = UNSET
    """The content, by the rules of ``TemplateContentInput``. A campaign template has no draft, so where those rules
    name the draft, they mean the campaign template itself. For a ``simple`` campaign template, send only ``text``."""


class UpdateCampaignTemplateRequestDict(TypedDict):
    name: NotRequired[str]
    content: NotRequired[TemplateContentInputUpdateCampaignTemplateRequestDict]
