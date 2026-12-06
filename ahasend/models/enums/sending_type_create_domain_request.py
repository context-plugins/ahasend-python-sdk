from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SendingTypeCreateDomainRequest(str, Enum):
    """The type of email that you send from the domain. Omit to create a transactional domain. Null and empty values are
    refused."""

    TRANSACTIONAL = "transactional"
    MARKETING = "marketing"

    __str__ = str.__str__


SendingTypeCreateDomainRequestOrStr: TypeAlias = Annotated[
    SendingTypeCreateDomainRequest | str, open_enum_validator(SendingTypeCreateDomainRequest)
]
