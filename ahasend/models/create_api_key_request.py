from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateApiKeyRequest(SdkBaseModel):
    label: str
    """Human-readable label for the API key; must not be empty"""

    scopes: list[str]
    """Array of scope strings to grant to this API key"""

    ip_allow_list: Optional[list[str]] = UNSET
    """Optional list of source IPs allowed to authenticate with this key. Each entry is a CIDR block (e.g.
    ``203.0.113.0/24``) or a bare IPv4/IPv6 address (stored as a ``/32`` or ``/128``). Entries are canonicalized (host
    bits are masked) and de-duplicated. The allow-all prefixes ``0.0.0.0/0`` and ``::/0`` are rejected, and at most 100
    entries are allowed after de-duplication. Omit the field or pass an empty array to leave the key usable from any
    IP."""


class CreateApiKeyRequestDict(TypedDict):
    label: str
    scopes: list[str]
    ip_allow_list: NotRequired[list[str]]
