from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.template_editor_create_campaign_template_request import TemplateEditorCreateCampaignTemplateRequestOrStr
from .template_content_input_create_campaign_template_request import (
    TemplateContentInputCreateCampaignTemplateRequest,
    TemplateContentInputCreateCampaignTemplateRequestDict,
)


class CreateCampaignTemplateRequest(SdkBaseModel):
    """A new campaign template."""

    model_config = ConfigDict(extra="forbid")

    name: str
    """Campaign template name. Spaces around it are dropped."""

    editor: Optional[TemplateEditorCreateCampaignTemplateRequestOrStr] = UNSET
    """Required when ``content`` holds neither ``mjml`` nor ``html``. ``content.mjml`` means ``advanced`` and
    ``content.html`` means ``html``; an ``editor`` that disagrees with the content is refused."""

    content: Optional[TemplateContentInputCreateCampaignTemplateRequest] = UNSET
    """The content, by the rules of ``TemplateContentInput``. A campaign template has no draft, so where those rules
    name the draft, they mean the campaign template itself."""


class CreateCampaignTemplateRequestDict(TypedDict):
    name: str
    editor: NotRequired[TemplateEditorCreateCampaignTemplateRequestOrStr]
    content: NotRequired[TemplateContentInputCreateCampaignTemplateRequestDict]
