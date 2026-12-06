from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutcomeAhaSendApiV2ListsApi(str, Enum):
    """``added`` created the membership, ``already_member`` found one and left it untouched whatever its status,
    ``not_found`` matched no contact in this account, and ``invalid`` was decidable from the payload alone."""

    ADDED = "added"
    ALREADY_MEMBER = "already_member"
    NOT_FOUND = "not_found"
    INVALID = "invalid"

    __str__ = str.__str__


OutcomeAhaSendApiV2ListsApiOrStr: TypeAlias = Annotated[
    OutcomeAhaSendApiV2ListsApi | str, open_enum_validator(OutcomeAhaSendApiV2ListsApi)
]
