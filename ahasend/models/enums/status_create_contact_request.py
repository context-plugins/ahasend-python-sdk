from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCreateContactRequest(str, Enum):
    """Defaults to ``enabled`` when omitted or null"""

    ENABLED = "enabled"
    DISABLED = "disabled"
    BLOCKED = "blocked"

    __str__ = str.__str__


StatusCreateContactRequestOrStr: TypeAlias = Annotated[
    StatusCreateContactRequest | str, open_enum_validator(StatusCreateContactRequest)
]
