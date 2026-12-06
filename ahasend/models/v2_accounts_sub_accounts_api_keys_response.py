from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .api_key_scope import ApiKeyScope, ApiKeyScopeDict


class V2AccountsSubAccountsApiKeysResponse(SdkBaseModel):
    object_: Literal["api_key"] = Field(default="api_key", alias="object")
    """Object type identifier"""

    id: UUID
    """Unique identifier for the API key"""

    created_at: RFC3339DateTime
    """When the API key was created"""

    updated_at: RFC3339DateTime
    """When the API key was last updated"""

    last_used_at: RFC3339DateTime | None
    """When the API key was last used (updates every 5-10 minutes)"""

    account_id: UUID
    """Account ID this API key belongs to"""

    label: str
    """Human-readable label for the API key"""

    public_key: str
    """Public portion of the API key"""

    scopes: list[ApiKeyScope]
    """Scopes granted to this API key"""

    ip_allow_list: list[str]
    """Source IPs allowed to authenticate with this API key, as canonical CIDR blocks (a bare address is stored as a
    ``/32`` for IPv4 or ``/128`` for IPv6). Always present; an empty array means the key may be used from any source IP.
    When non-empty, an authenticated request whose client IP is not covered by an entry is rejected with HTTP 403 on
    every v2 endpoint, regardless of the key's scopes."""

    secret_key: str
    """One-time secret key. Store it immediately. Exact successful idempotent replays return the same secret during the
    5-minute encrypted replay window."""


class V2AccountsSubAccountsApiKeysResponseDict(TypedDict):
    object_: Literal["api_key"]
    id: UUID
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    last_used_at: RFC3339DateTime | None
    account_id: UUID
    label: str
    public_key: str
    scopes: list[ApiKeyScopeDict]
    ip_allow_list: list[str]
    secret_key: str
