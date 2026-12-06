from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeliveryTime(SdkBaseModel):
    recipient_domain: str
    """The recipient domain"""

    delivery_time: float
    """The average time from reception to delivery in seconds"""

    count: int
    """Number of delivered messages included in the average"""


class DeliveryTimeDict(TypedDict):
    recipient_domain: str
    delivery_time: float
    count: int
