from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdempotentReplayedCreateRoute(str, Enum):
    FALSE = "false"

    __str__ = str.__str__


IdempotentReplayedCreateRouteOrStr: TypeAlias = Annotated[
    IdempotentReplayedCreateRoute | str, open_enum_validator(IdempotentReplayedCreateRoute)
]
