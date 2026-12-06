from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """``user`` for a version published in the dashboard, ``api_key`` for one published through the API"""

    USER = "user"
    API_KEY = "api_key"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
