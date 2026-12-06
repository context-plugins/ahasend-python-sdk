from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TemplateEditorCreateCampaignRequest(str, Enum):
    """The editor of the design. Without ``content`` the campaign gets an empty design of this editor, which the
    dashboard's editor opens. With ``content``, it is required when the content holds neither ``mjml`` nor ``html``, and
    must agree with it otherwise. Not accepted with ``template_id``, whose editor the design keeps."""

    ADVANCED = "advanced"
    SIMPLE = "simple"
    HTML = "html"

    __str__ = str.__str__


TemplateEditorCreateCampaignRequestOrStr: TypeAlias = Annotated[
    TemplateEditorCreateCampaignRequest | str, open_enum_validator(TemplateEditorCreateCampaignRequest)
]
