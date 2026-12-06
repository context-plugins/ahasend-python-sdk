from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class DeliveryEvent(SdkBaseModel):
    time: RFC3339DateTime
    """Timestamp of the delivery event"""

    log: str
    """Log message for the delivery event"""

    status: str
    """Status of the delivery event"""


class DeliveryEventDict(TypedDict):
    time: RFC3339DateTime
    log: str
    status: str
