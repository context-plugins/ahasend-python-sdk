from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .pagination_info import PaginationInfo, PaginationInfoDict
from .sub_account import SubAccount, SubAccountDict


class PaginatedSubAccountsResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    """Object type identifier"""

    data: list[SubAccount]
    """Array of sub accounts"""

    pagination: PaginationInfo


class PaginatedSubAccountsResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[SubAccountDict]
    pagination: PaginationInfoDict
