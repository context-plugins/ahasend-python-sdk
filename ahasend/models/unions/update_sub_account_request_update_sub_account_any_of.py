from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..update_sub_account_request import UpdateSubAccountRequest, UpdateSubAccountRequestDict
from ..update_sub_account_request_update_sub_account import (
    UpdateSubAccountRequestUpdateSubAccount,
    UpdateSubAccountRequestUpdateSubAccountDict,
)
from ..update_sub_account_request_update_sub_account_with_monthly_credit import (
    UpdateSubAccountRequestUpdateSubAccountWithMonthlyCredit,
    UpdateSubAccountRequestUpdateSubAccountWithMonthlyCreditDict,
)

UpdateSubAccountRequestUpdateSubAccountAnyOf: TypeAlias = Annotated[
    (
        UpdateSubAccountRequest
        | UpdateSubAccountRequestUpdateSubAccount
        | UpdateSubAccountRequestUpdateSubAccountWithMonthlyCredit
        | Unknown
    ),
    Field(union_mode="left_to_right"),
]
"""At least one non-null field must be provided, and at least one provided value must differ from the current value.
Omitted or null fields are left unchanged."""

UpdateSubAccountRequestUpdateSubAccountAnyOfDict: TypeAlias = (
    UpdateSubAccountRequestDict
    | UpdateSubAccountRequestUpdateSubAccountDict
    | UpdateSubAccountRequestUpdateSubAccountWithMonthlyCreditDict
)
