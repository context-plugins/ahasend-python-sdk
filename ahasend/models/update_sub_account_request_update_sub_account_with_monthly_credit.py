from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateSubAccountRequestUpdateSubAccountWithMonthlyCredit(SdkBaseModel):
    monthly_credit: int


class UpdateSubAccountRequestUpdateSubAccountWithMonthlyCreditDict(TypedDict):
    monthly_credit: int
