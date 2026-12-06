from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .template_version import TemplateVersion, TemplateVersionDict


class TemplateVersionsResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    """Object type identifier"""

    data: list[TemplateVersion]
    """The template's versions, newest first. A template keeps its 50 most recent versions, so the list is not
    paginated."""


class TemplateVersionsResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[TemplateVersionDict]
