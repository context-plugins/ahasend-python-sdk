from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class TemplateContentInputUpdateCampaignTemplateRequest(SdkBaseModel):
    """The content, by the rules of ``TemplateContentInput``. A campaign template has no draft, so where those rules
    name the draft, they mean the campaign template itself. For a ``simple`` campaign template, send only ``text``."""

    model_config = ConfigDict(extra="forbid")

    mjml: Optional[str] = UNSET
    """The MJML source. Only for ``advanced`` templates. It is compiled in strict mode, and every problem strict
    validation finds is refused with its line. Images must use full ``https://`` URLs: the API cannot upload files."""

    html: Optional[str] = UNSET
    """The HTML. Only for ``html`` templates; the HTML of a ``simple`` template can be changed only in the dashboard.
    Images and stylesheets must use full ``https://`` URLs: the API cannot upload files."""

    text: OptionalNullable[str] = UNSET
    """The plain text version. Null makes it from the HTML."""

    text_is_custom: Optional[bool] = UNSET
    """Accepted so a read ``content`` can be sent back, and ignored. The text rules decide it."""


class TemplateContentInputUpdateCampaignTemplateRequestDict(TypedDict):
    mjml: NotRequired[str]
    html: NotRequired[str]
    text: NotRequired[str | None]
    text_is_custom: NotRequired[bool]
