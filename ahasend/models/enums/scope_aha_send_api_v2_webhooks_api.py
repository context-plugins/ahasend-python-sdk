from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScopeAhaSendApiV2WebhooksApi(str, Enum):
    """Webhook scope"""

    GLOBAL = "global"
    SCOPED = "scoped"

    __str__ = str.__str__


ScopeAhaSendApiV2WebhooksApiOrStr: TypeAlias = Annotated[
    ScopeAhaSendApiV2WebhooksApi | str, open_enum_validator(ScopeAhaSendApiV2WebhooksApi)
]
