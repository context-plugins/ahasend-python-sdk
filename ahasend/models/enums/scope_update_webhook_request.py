from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScopeUpdateWebhookRequest(str, Enum):
    """Webhook scope. Omit or send null to keep the current scope."""

    GLOBAL = "global"
    SCOPED = "scoped"

    __str__ = str.__str__


ScopeUpdateWebhookRequestOrStr: TypeAlias = Annotated[
    ScopeUpdateWebhookRequest | str, open_enum_validator(ScopeUpdateWebhookRequest)
]
