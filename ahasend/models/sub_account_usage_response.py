from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .billing_period import BillingPeriod, BillingPeriodDict
from .parent import Parent, ParentDict
from .sub_account_sub_account_usage_response import (
    SubAccountSubAccountUsageResponse,
    SubAccountSubAccountUsageResponseDict,
)
from .sub_account_usage_breakdown import SubAccountUsageBreakdown, SubAccountUsageBreakdownDict
from .sub_account_usage_breakdown_sub_account_usage_response import (
    SubAccountUsageBreakdownSubAccountUsageResponse,
    SubAccountUsageBreakdownSubAccountUsageResponseDict,
)


class SubAccountUsageResponse(SdkBaseModel):
    billing_period: BillingPeriod
    currency: str
    """Currency code used for cost allocation"""

    allocation_method: Literal["proportional"] = "proportional"
    """Method used to allocate the pooled parent invoice cost"""

    allocation_note: str
    """Disclaimer explaining that allocated cost is not standalone sub-account pricing"""

    parent: Parent
    sub_accounts: list[SubAccountSubAccountUsageResponse]
    """Per-sub-account usage and allocated cost"""

    removed_sub_accounts: SubAccountUsageBreakdownSubAccountUsageResponse
    """Aggregated usage from sub accounts deleted during the period; still billed to the parent and not identified
    individually"""

    total: SubAccountUsageBreakdown


class SubAccountUsageResponseDict(TypedDict):
    billing_period: BillingPeriodDict
    currency: str
    allocation_method: Literal["proportional"]
    allocation_note: str
    parent: ParentDict
    sub_accounts: list[SubAccountSubAccountUsageResponseDict]
    removed_sub_accounts: SubAccountUsageBreakdownSubAccountUsageResponseDict
    total: SubAccountUsageBreakdownDict
