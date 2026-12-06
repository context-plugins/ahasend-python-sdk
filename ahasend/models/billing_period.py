from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class BillingPeriod(SdkBaseModel):
    start: RFC3339DateTime
    """Billing period start"""

    end: RFC3339DateTime
    """Billing period end"""


class BillingPeriodDict(TypedDict):
    start: RFC3339DateTime
    end: RFC3339DateTime
