from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.scope_variant_wghoqa import ScopeVariantWghoqaOrStr


class CreatedSmtpCredential(SdkBaseModel):
    object_: Literal["credential_smtp"] = Field(default="credential_smtp", alias="object")
    """Object type identifier"""

    id: UUID
    """Unique identifier for the SMTP credential"""

    created_at: RFC3339DateTime
    """When the credential was created"""

    updated_at: RFC3339DateTime
    """When the credential was last updated"""

    name: str
    """Credential name"""

    username: str
    """SMTP username"""

    sandbox: bool
    """Whether this is a sandbox credential"""

    scope: ScopeVariantWghoqaOrStr
    """Credential scope"""

    domains: list[str]
    """Domains this credential can send from. Always present; global credentials return an empty array."""

    password: str
    """SMTP password. Returned only when the credential is created."""


class CreatedSmtpCredentialDict(TypedDict):
    object_: Literal["credential_smtp"]
    id: UUID
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    name: str
    username: str
    sandbox: bool
    scope: ScopeVariantWghoqaOrStr
    domains: list[str]
    password: str
