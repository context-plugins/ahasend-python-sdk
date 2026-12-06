from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .delivery_time_delivery_time_statistics import (
    DeliveryTimeDeliveryTimeStatistics,
    DeliveryTimeDeliveryTimeStatisticsDict,
)


class DeliveryTimeStatistics(SdkBaseModel):
    from_timestamp: RFC3339DateTime
    """Start time of the statistics bucket"""

    to_timestamp: RFC3339DateTime
    """End time of the statistics bucket"""

    avg_delivery_time: float
    """Average delivery time in seconds"""

    delivered_count: int
    """Number of messages"""

    delivery_times: list[DeliveryTimeDeliveryTimeStatistics]


class DeliveryTimeStatisticsDict(TypedDict):
    from_timestamp: RFC3339DateTime
    to_timestamp: RFC3339DateTime
    avg_delivery_time: float
    delivered_count: int
    delivery_times: list[DeliveryTimeDeliveryTimeStatisticsDict]
