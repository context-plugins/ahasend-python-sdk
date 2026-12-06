from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdempotentReplayedCreateWebhook(str, Enum):
    FALSE = "false"

    __str__ = str.__str__


IdempotentReplayedCreateWebhookOrStr: TypeAlias = Annotated[
    IdempotentReplayedCreateWebhook | str, open_enum_validator(IdempotentReplayedCreateWebhook)
]
