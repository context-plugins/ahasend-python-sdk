from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TemplateEditorCreateCampaignTemplateRequest(str, Enum):
    """Required when ``content`` holds neither ``mjml`` nor ``html``. ``content.mjml`` means ``advanced`` and
    ``content.html`` means ``html``; an ``editor`` that disagrees with the content is refused."""

    ADVANCED = "advanced"
    SIMPLE = "simple"
    HTML = "html"

    __str__ = str.__str__


TemplateEditorCreateCampaignTemplateRequestOrStr: TypeAlias = Annotated[
    TemplateEditorCreateCampaignTemplateRequest | str, open_enum_validator(TemplateEditorCreateCampaignTemplateRequest)
]
