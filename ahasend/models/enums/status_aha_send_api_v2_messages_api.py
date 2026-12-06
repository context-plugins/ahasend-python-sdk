from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAhaSendApiV2MessagesApi(str, Enum):
    """Status of the message"""

    QUEUED = "queued"
    SCHEDULED = "scheduled"
    ERROR = "error"

    __str__ = str.__str__


StatusAhaSendApiV2MessagesApiOrStr: TypeAlias = Annotated[
    StatusAhaSendApiV2MessagesApi | str, open_enum_validator(StatusAhaSendApiV2MessagesApi)
]
