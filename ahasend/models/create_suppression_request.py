from __future__ import annotations

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CreateSuppressionRequest(SdkBaseModel):
    email: EmailStr
    """Email address to suppress"""

    domain: Optional[str] = UNSET
    """Domain for which to suppress the email"""

    reason: Optional[str] = UNSET
    """Reason for suppression"""

    expires_at: RFC3339DateTime
    """When the suppression expires (RFC3339 format)"""


class CreateSuppressionRequestDict(TypedDict):
    email: EmailStr
    domain: NotRequired[str]
    reason: NotRequired[str]
    expires_at: RFC3339DateTime
