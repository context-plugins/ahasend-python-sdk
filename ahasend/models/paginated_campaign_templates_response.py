from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .campaign_template import CampaignTemplate, CampaignTemplateDict
from .pagination_info import PaginationInfo, PaginationInfoDict


class PaginatedCampaignTemplatesResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    """Object type identifier"""

    data: list[CampaignTemplate]
    """Array of campaign templates, each without its ``content``"""

    pagination: PaginationInfo


class PaginatedCampaignTemplatesResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[CampaignTemplateDict]
    pagination: PaginationInfoDict
