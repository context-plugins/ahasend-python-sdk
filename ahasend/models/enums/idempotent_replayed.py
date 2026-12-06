from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdempotentReplayed(str, Enum):
    TRUE = "true"

    __str__ = str.__str__


IdempotentReplayedOrStr: TypeAlias = Annotated[IdempotentReplayed | str, open_enum_validator(IdempotentReplayed)]
