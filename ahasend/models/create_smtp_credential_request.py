from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .enums.scope import ScopeOrStr


class CreateSmtpCredentialRequest(SdkBaseModel):
    name: str
    """Credential name"""

    sandbox: bool = False
    """Whether this is a sandbox credential"""

    scope: ScopeOrStr
    """Credential scope - "global" or "scoped"
    """

    domains: OptionalNullable[list[str]] = UNSET
    """For ``scoped``, a non-empty array is required. For ``global``, this may be omitted, null, empty, or non-empty;
    supplied values are accepted but ignored."""


class CreateSmtpCredentialRequestDict(TypedDict):
    name: str
    sandbox: NotRequired[bool]
    scope: ScopeOrStr
    domains: NotRequired[list[str] | None]
