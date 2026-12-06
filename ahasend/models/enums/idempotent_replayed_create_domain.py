from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdempotentReplayedCreateDomain(str, Enum):
    TRUE = "true"
    FALSE = "false"

    __str__ = str.__str__


IdempotentReplayedCreateDomainOrStr: TypeAlias = Annotated[
    IdempotentReplayedCreateDomain | str, open_enum_validator(IdempotentReplayedCreateDomain)
]
