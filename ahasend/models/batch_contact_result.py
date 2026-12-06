from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact import Contact, ContactDict
from .enums.outcome import OutcomeOrStr


class BatchContactResult(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    position: int
    email: str
    """Normalized input email, or empty when the input email was not a string"""

    outcome: OutcomeOrStr
    contact: Optional[Contact] = UNSET
    """Public contact projection. Attribute reads are legacy-safe: values can contain null, booleans, numbers, strings,
    arrays, or nested objects even though new writes accept only canonical dashboard-defined values."""

    reason: Optional[str] = UNSET
    """Caller-safe reason present only for failed records"""


class BatchContactResultDict(TypedDict):
    position: int
    email: str
    outcome: OutcomeOrStr
    contact: NotRequired[ContactDict]
    reason: NotRequired[str]
