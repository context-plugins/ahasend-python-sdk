from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SandboxResult(str, Enum):
    """The result of the sandbox send"""

    DELIVER = "deliver"
    BOUNCE = "bounce"
    DEFER = "defer"
    FAIL = "fail"
    SUPPRESS = "suppress"

    __str__ = str.__str__


SandboxResultOrStr: TypeAlias = Annotated[SandboxResult | str, open_enum_validator(SandboxResult)]
