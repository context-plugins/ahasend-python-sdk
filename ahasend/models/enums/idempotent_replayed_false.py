from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdempotentReplayedFalse(str, Enum):
    FALSE = "false"

    __str__ = str.__str__


IdempotentReplayedFalseOrStr: TypeAlias = Annotated[
    IdempotentReplayedFalse | str, open_enum_validator(IdempotentReplayedFalse)
]
