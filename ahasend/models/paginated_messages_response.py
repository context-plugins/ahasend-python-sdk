from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .message_summary import MessageSummary, MessageSummaryDict
from .pagination_info import PaginationInfo, PaginationInfoDict


class PaginatedMessagesResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    """Object type identifier"""

    data: list[MessageSummary]
    """Array of message summaries (content and content_parsed fields omitted for performance)"""

    pagination: PaginationInfo


class PaginatedMessagesResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[MessageSummaryDict]
    pagination: PaginationInfoDict
