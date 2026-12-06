from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_aha_send_api_v2_sub_accounts_api import StatusAhaSendApiV2SubAccountsApiOrStr


class SubAccount(SdkBaseModel):
    object_: Literal["sub_account"] = Field(default="sub_account", alias="object")
    """Object type identifier"""

    id: UUID
    """Unique identifier for the sub account"""

    parent_account_id: UUID
    """Parent account ID"""

    created_at: RFC3339DateTime
    """When the sub account was created"""

    name: str
    """Sub account name"""

    website: str
    """Account website, stored as a bare domain such as ``acme.com``"""

    status: StatusAhaSendApiV2SubAccountsApiOrStr
    """Current sub-account status"""

    monthly_credit: int
    """Optional monthly cap; 0 means no cap"""

    domain_count: int
    """Number of domains owned by the sub account"""

    member_count: int
    """Number of direct members on the sub account"""

    last_activity_at: RFC3339DateTime | None
    """Last recorded sub-account email activity"""


class SubAccountDict(TypedDict):
    object_: Literal["sub_account"]
    id: UUID
    parent_account_id: UUID
    created_at: RFC3339DateTime
    name: str
    website: str
    status: StatusAhaSendApiV2SubAccountsApiOrStr
    monthly_credit: int
    domain_count: int
    member_count: int
    last_activity_at: RFC3339DateTime | None
