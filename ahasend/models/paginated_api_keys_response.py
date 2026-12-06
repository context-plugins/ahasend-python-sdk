from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .api_key import ApiKey, ApiKeyDict
from .pagination_info import PaginationInfo, PaginationInfoDict


class PaginatedApiKeysResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    """Object type identifier"""

    data: list[ApiKey]
    """Array of API keys"""

    pagination: PaginationInfo


class PaginatedApiKeysResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[ApiKeyDict]
    pagination: PaginationInfoDict
