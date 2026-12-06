from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .template_publisher import TemplatePublisher, TemplatePublisherDict


class TemplateVersion(SdkBaseModel):
    """One published version of a template, without its content."""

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


class TemplateVersionDict(TypedDict):
    object_: Literal["template_version"]
    id: UUID
    version: int
    published_at: RFC3339DateTime
    published_by: TemplatePublisherDict | None
