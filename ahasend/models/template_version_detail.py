from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .address import Address, AddressDict
from .template_content import TemplateContent, TemplateContentDict
from .template_publisher import TemplatePublisher, TemplatePublisherDict
from .template_variable import TemplateVariable, TemplateVariableDict


class TemplateVersionDetail(SdkBaseModel):
    object_: Literal["template_version"] = Field(default="template_version", alias="object")
    """Object type identifier"""

    id: UUID
    """Version ID"""

    version: int
    """The version number, counted from 1 for each template"""

    published_at: RFC3339DateTime
    """When the version was published"""

    published_by: TemplatePublisher | None
    """Who published the version. Null when this is not known, as for versions made before versions recorded it, or when
    the user or API key was deleted for good."""

    subject: str
    """The version's subject"""

    preheader: str
    """The version's preview text"""

    variables: list[TemplateVariable]
    """Every variable the version uses, as saved when the version was published. A version published before kinds were
    recorded shows every variable as ``value``, with no ``item_fields``; save and publish the template again to get a
    version that records them."""

    from_: Address | None = Field(alias="from")
    """The version's default sender. Null when it has none."""

    reply_to: Address | None
    """The version's default reply-to address. Null when it has none. Its ``name`` is always empty."""

    content: TemplateContent | None
    """The version's content. Null when the version has no body."""


class TemplateVersionDetailDict(TypedDict):
    object_: Literal["template_version"]
    id: UUID
    version: int
    published_at: RFC3339DateTime
    published_by: TemplatePublisherDict | None
    subject: str
    preheader: str
    variables: list[TemplateVariableDict]
    from_: AddressDict | None
    reply_to: AddressDict | None
    content: TemplateContentDict | None
