from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .domain import Domain, DomainDict
from .pagination_info import PaginationInfo, PaginationInfoDict


class PaginatedDomainsResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    """Object type identifier"""

    data: list[Domain]
    """Array of domains"""

    pagination: PaginationInfo


class PaginatedDomainsResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[DomainDict]
    pagination: PaginationInfoDict
