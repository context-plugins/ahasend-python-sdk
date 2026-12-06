from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import EmailStr, Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class Suppression(SdkBaseModel):
    object_: Literal["suppression"] = Field(default="suppression", alias="object")
    """Object type identifier"""

    id: UUID
    """Unique identifier for the suppression"""

    created_at: RFC3339DateTime
    """When the suppression was created"""

    email: EmailStr
    """Suppressed email address"""

    domain: str
    """Domain for which the email is suppressed"""

    reason: str
    """Reason for suppression"""

    protected: bool
    """Whether a bulk wipe must keep this suppression. Read-only. True when AhaSend recorded the recipient's own
    decision -- they unsubscribed, or they reported a message as spam. It is not derived from the ``reason`` you send:
    suppressions you create yourself are never protected, whatever reason they carry, so your own wipe can always clear
    them. Suppressions predating this field are also protected when they record a complaint under the earlier ``FBL
    Abuse Report`` spelling, which nothing writes any more. It says nothing about whether the address can be mailed,
    which ``expires_at`` alone answers, and it does not exempt the row from expiring."""

    expires_at: RFC3339DateTime
    """When the suppression expires"""


class SuppressionDict(TypedDict):
    object_: Literal["suppression"]
    id: UUID
    created_at: RFC3339DateTime
    email: EmailStr
    domain: str
    reason: str
    protected: bool
    expires_at: RFC3339DateTime
