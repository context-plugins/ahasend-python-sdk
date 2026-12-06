from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubAccountUsageBreakdownSubAccountUsageResponse(SdkBaseModel):
    """Aggregated usage from sub accounts deleted during the period; still billed to the parent and not identified
    individually"""

    account_id: Optional[UUID] = UNSET
    """Account ID for this usage bucket"""

    name: Optional[str] = UNSET
    """Sub account name when this bucket is for a sub account"""

    reception_count: int
    """Number of received messages in the billing period"""

    allocated_cost: float
    """Proportional allocated cost for this usage bucket"""


class SubAccountUsageBreakdownSubAccountUsageResponseDict(TypedDict):
    account_id: NotRequired[UUID]
    name: NotRequired[str]
    reception_count: int
    allocated_cost: float
