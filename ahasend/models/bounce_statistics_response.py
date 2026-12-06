from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .bounce_statistics import BounceStatistics, BounceStatisticsDict


class BounceStatisticsResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    """Object type identifier"""

    data: list[BounceStatistics]
    """Array of bounce statistics"""


class BounceStatisticsResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[BounceStatisticsDict]
