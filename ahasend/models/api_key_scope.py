from __future__ import annotations

from uuid import UUID

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class ApiKeyScope(SdkBaseModel):
    id: UUID
    """Unique identifier for the scope"""

    created_at: RFC3339DateTime
    """When the scope was created"""

    updated_at: RFC3339DateTime
    """When the scope was last updated"""

    api_key_id: UUID
    """ID of the API key this scope belongs to"""

    scope: str
    """The scope string"""

    domain_id: UUID | None
    """Domain ID for domain-specific scopes; always present and null for non-domain scopes"""


class ApiKeyScopeDict(TypedDict):
    id: UUID
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    api_key_id: UUID
    scope: str
    domain_id: UUID | None
