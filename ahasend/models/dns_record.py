from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DnsRecord(SdkBaseModel):
    type_: str = Field(alias="type")
    """DNS record type (e.g., CNAME, TXT, MX)"""

    label: Optional[str] = UNSET
    """Human-readable DNS record label"""

    host: str
    """DNS record host/name"""

    content: str
    """DNS record content/value"""

    required: bool
    """Whether this DNS record is required for domain verification"""

    propagated: bool
    """Whether this DNS record has been propagated and verified"""


class DnsRecordDict(TypedDict):
    type_: str
    label: NotRequired[str]
    host: str
    content: str
    required: bool
    propagated: bool
