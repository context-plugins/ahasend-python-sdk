from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SendingType(str, Enum):
    """The type of email that you send from the domain. Omit to leave the current value unchanged. Null and empty values
    are refused. A change applies to new messages in a maximum of five minutes."""

    TRANSACTIONAL = "transactional"
    MARKETING = "marketing"

    __str__ = str.__str__


SendingTypeOrStr: TypeAlias = Annotated[SendingType | str, open_enum_validator(SendingType)]
