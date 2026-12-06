from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .pagination_info import PaginationInfo, PaginationInfoDict
from .suppression import Suppression, SuppressionDict


class PaginatedSuppressionsResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    """Object type identifier"""

    data: list[Suppression]
    """Array of suppressions"""

    pagination: PaginationInfo


class PaginatedSuppressionsResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[SuppressionDict]
    pagination: PaginationInfoDict
