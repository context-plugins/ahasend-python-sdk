from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScopeVariantWghoqa(str, Enum):
    """Credential scope"""

    GLOBAL = "global"
    SCOPED = "scoped"

    __str__ = str.__str__


ScopeVariantWghoqaOrStr: TypeAlias = Annotated[ScopeVariantWghoqa | str, open_enum_validator(ScopeVariantWghoqa)]
