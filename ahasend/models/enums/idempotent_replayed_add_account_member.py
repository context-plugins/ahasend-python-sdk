from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdempotentReplayedAddAccountMember(str, Enum):
    TRUE = "true"
    FALSE = "false"

    __str__ = str.__str__


IdempotentReplayedAddAccountMemberOrStr: TypeAlias = Annotated[
    IdempotentReplayedAddAccountMember | str, open_enum_validator(IdempotentReplayedAddAccountMember)
]
