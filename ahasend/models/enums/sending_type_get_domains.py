from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SendingTypeGetDomains(str, Enum):
    TRANSACTIONAL = "transactional"
    MARKETING = "marketing"

    __str__ = str.__str__


SendingTypeGetDomainsOrStr: TypeAlias = Annotated[
    SendingTypeGetDomains | str, open_enum_validator(SendingTypeGetDomains)
]
