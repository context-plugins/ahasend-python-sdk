from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAhaSendApiV2SubAccountsApi(str, Enum):
    """Current sub-account status"""

    ACTIVE = "active"
    SUSPENDED = "suspended"
    PARENT_SUSPENDED = "parent-suspended"
    DELETED = "deleted"

    __str__ = str.__str__


StatusAhaSendApiV2SubAccountsApiOrStr: TypeAlias = Annotated[
    StatusAhaSendApiV2SubAccountsApi | str, open_enum_validator(StatusAhaSendApiV2SubAccountsApi)
]
