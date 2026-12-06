from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .delivery_time_statistics import DeliveryTimeStatistics, DeliveryTimeStatisticsDict


class DeliveryTimeStatisticsResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    """Object type identifier"""

    data: list[DeliveryTimeStatistics]
    """Array of delivery time statistics"""


class DeliveryTimeStatisticsResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[DeliveryTimeStatisticsDict]
