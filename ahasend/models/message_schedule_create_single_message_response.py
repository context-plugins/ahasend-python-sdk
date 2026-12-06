from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class MessageScheduleCreateSingleMessageResponse(SdkBaseModel):
    """Provided if the request contained a schedule"""

    first_attempt: Optional[RFC3339DateTime] = UNSET
    """The time to make the first attempt for delivering the message. Must be RFC3339 format, in the future, and within
    7 days of the request."""

    expires: Optional[RFC3339DateTime] = UNSET
    """Expire and drop the message if not delivered by this time. Must be RFC3339 format, in the future, and within 8
    days of the request."""


class MessageScheduleCreateSingleMessageResponseDict(TypedDict):
    first_attempt: NotRequired[RFC3339DateTime]
    expires: NotRequired[RFC3339DateTime]
