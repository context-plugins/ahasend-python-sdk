from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .address import Address, AddressDict
from .template_content import TemplateContent, TemplateContentDict
from .template_variable import TemplateVariable, TemplateVariableDict


class TemplateDraft(SdkBaseModel):
    """A template's draft: the changes saved in the dashboard or through the API that are not published yet. Sends use
    the published copy until the draft is published."""

    object_: Literal["template_draft"] = Field(default="template_draft", alias="object")
    """Object type identifier"""

    template_id: UUID
    """The template the draft belongs to"""

    updated_at: RFC3339DateTime
    """When the draft last changed"""

    subject: str
    """The draft's subject"""

    preheader: str
    """The draft's preview text"""

    variables: list[TemplateVariable]
    """Every variable the draft uses, as a send would require them once the draft is published"""

    from_: Address | None = Field(alias="from")
    """The draft's default sender. Null when it has none."""

    reply_to: Address | None
    """The draft's default reply-to address. Null when it has none. Its ``name`` is always empty."""

    content: TemplateContent | None
    """The draft's content. Null when the draft has no body."""


class TemplateDraftDict(TypedDict):
    object_: Literal["template_draft"]
    template_id: UUID
    updated_at: RFC3339DateTime
    subject: str
    preheader: str
    variables: list[TemplateVariableDict]
    from_: AddressDict | None
    reply_to: AddressDict | None
    content: TemplateContentDict | None
