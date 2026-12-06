from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .bounce import Bounce, BounceDict


class BounceStatistics(SdkBaseModel):
    from_timestamp: RFC3339DateTime
    """Start time of the statistics bucket"""

    to_timestamp: RFC3339DateTime
    """End time of the statistics bucket"""

    bounces: list[Bounce]
    """Bounce count per bounce classification"""


class BounceStatisticsDict(TypedDict):
    from_timestamp: RFC3339DateTime
    to_timestamp: RFC3339DateTime
    bounces: list[BounceDict]
