from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .pagination_info import PaginationInfo, PaginationInfoDict
from .template import Template, TemplateDict


class PaginatedTemplatesResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    """Object type identifier"""

    data: list[Template]
    """Array of templates, each without its ``content``"""

    pagination: PaginationInfo


class PaginatedTemplatesResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[TemplateDict]
    pagination: PaginationInfoDict
