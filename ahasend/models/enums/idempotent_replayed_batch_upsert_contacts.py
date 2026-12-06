from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdempotentReplayedBatchUpsertContacts(str, Enum):
    FALSE = "false"

    __str__ = str.__str__


IdempotentReplayedBatchUpsertContactsOrStr: TypeAlias = Annotated[
    IdempotentReplayedBatchUpsertContacts | str, open_enum_validator(IdempotentReplayedBatchUpsertContacts)
]
