from __future__ import annotations

from uuid import UUID

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.role import RoleOrStr


class UserAccount(SdkBaseModel):
    created_at: RFC3339DateTime
    """When the relationship was created"""

    updated_at: RFC3339DateTime
    """When the relationship was last updated"""

    user_id: UUID
    """User ID"""

    account_id: UUID
    """Account ID"""

    role: RoleOrStr
    """User role in the account"""


class UserAccountDict(TypedDict):
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    user_id: UUID
    account_id: UUID
    role: RoleOrStr
