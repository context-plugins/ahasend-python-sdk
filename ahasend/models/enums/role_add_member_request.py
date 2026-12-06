from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RoleAddMemberRequest(str, Enum):
    """Role to assign to the user"""

    ADMINISTRATOR = "Administrator"
    DEVELOPER = "Developer"
    ANALYST = "Analyst"
    BILLING_MANAGER = "Billing Manager"

    __str__ = str.__str__


RoleAddMemberRequestOrStr: TypeAlias = Annotated[RoleAddMemberRequest | str, open_enum_validator(RoleAddMemberRequest)]
