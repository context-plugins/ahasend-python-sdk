from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SendingTypeDomain(str, Enum):
    """The type of email that you send from the domain. The sending type affects your deliverability. Marketing email
    from a transactional domain can get your account paused."""

    TRANSACTIONAL = "transactional"
    MARKETING = "marketing"

    __str__ = str.__str__


SendingTypeDomainOrStr: TypeAlias = Annotated[SendingTypeDomain | str, open_enum_validator(SendingTypeDomain)]
