from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .deliverability_statistics import DeliverabilityStatistics, DeliverabilityStatisticsDict


class DeliverabilityStatisticsResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    """Object type identifier"""

    data: list[DeliverabilityStatistics]
    """Array of deliverability statistics"""


class DeliverabilityStatisticsResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[DeliverabilityStatisticsDict]
