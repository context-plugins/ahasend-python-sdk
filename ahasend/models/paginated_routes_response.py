from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .pagination_info import PaginationInfo, PaginationInfoDict
from .route import Route, RouteDict


class PaginatedRoutesResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    """Object type identifier"""

    data: list[Route]
    """Array of routes"""

    pagination: PaginationInfo


class PaginatedRoutesResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[RouteDict]
    pagination: PaginationInfoDict
