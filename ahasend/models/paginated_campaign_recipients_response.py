from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .campaign_recipient import CampaignRecipient, CampaignRecipientDict
from .pagination_info import PaginationInfo, PaginationInfoDict


class PaginatedCampaignRecipientsResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    """Object type identifier"""

    data: list[CampaignRecipient]
    """Array of recipients, by contact ID, the highest first"""

    pagination: PaginationInfo


class PaginatedCampaignRecipientsResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[CampaignRecipientDict]
    pagination: PaginationInfoDict
