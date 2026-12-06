from __future__ import annotations

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.role_add_member_request import RoleAddMemberRequestOrStr


class AddMemberRequest(SdkBaseModel):
    email: EmailStr
    """Email address of the user to add"""

    name: Optional[str] = UNSET
    """Display name for the user"""

    role: RoleAddMemberRequestOrStr
    """Role to assign to the user"""


class AddMemberRequestDict(TypedDict):
    email: EmailStr
    name: NotRequired[str]
    role: RoleAddMemberRequestOrStr
