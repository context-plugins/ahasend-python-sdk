from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class DeliverabilityStatistics(SdkBaseModel):
    from_timestamp: RFC3339DateTime
    """Start time of the statistics bucket"""

    to_timestamp: RFC3339DateTime
    """End time of the statistics bucket"""

    reception_count: int
    """Number of messages accepted for delivery"""

    delivered_count: int
    """Number of messages delivered"""

    deferred_count: int
    """Number of messages deferred"""

    bounced_count: int
    """Number of messages bounced"""

    failed_count: int
    """Number of messages failed"""

    suppressed_count: int
    """Number of messages suppressed"""

    opened_count: int
    """Number of messages opened at least once"""

    clicked_count: int
    """Number of messages that have at least one link in them clicked."""


class DeliverabilityStatisticsDict(TypedDict):
    from_timestamp: RFC3339DateTime
    to_timestamp: RFC3339DateTime
    reception_count: int
    delivered_count: int
    deferred_count: int
    bounced_count: int
    failed_count: int
    suppressed_count: int
    opened_count: int
    clicked_count: int
