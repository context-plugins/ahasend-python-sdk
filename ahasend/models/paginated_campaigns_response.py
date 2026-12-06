from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .campaign_list_item import CampaignListItem, CampaignListItemDict
from .pagination_info import PaginationInfo, PaginationInfoDict


class PaginatedCampaignsResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    """Object type identifier"""

    data: list[CampaignListItem]
    """Array of campaigns"""

    pagination: PaginationInfo


class PaginatedCampaignsResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[CampaignListItemDict]
    pagination: PaginationInfoDict
