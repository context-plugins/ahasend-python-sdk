from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TemplateEditorCreateTemplateRequest(str, Enum):
    """Required when ``content`` holds neither ``mjml`` nor ``html``. ``content.mjml`` means ``advanced`` and
    ``content.html`` means ``html``; an ``editor`` that disagrees with the content is refused."""

    ADVANCED = "advanced"
    SIMPLE = "simple"
    HTML = "html"

    __str__ = str.__str__


TemplateEditorCreateTemplateRequestOrStr: TypeAlias = Annotated[
    TemplateEditorCreateTemplateRequest | str, open_enum_validator(TemplateEditorCreateTemplateRequest)
]
