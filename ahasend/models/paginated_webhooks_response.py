from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .pagination_info import PaginationInfo, PaginationInfoDict
from .webhook import Webhook, WebhookDict


class PaginatedWebhooksResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    """Object type identifier"""

    data: list[Webhook]
    """Array of webhooks"""

    pagination: PaginationInfo


class PaginatedWebhooksResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[WebhookDict]
    pagination: PaginationInfoDict
