from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SuccessfulResponse(SdkBaseModel):
    success_count: Optional[int] = UNSET
    """Number of messages that were queued for sending."""

    fail_count: Optional[int] = UNSET
    """Number of messages that failed to be queued for sending."""

    failed_recipients: Optional[list[str]] = UNSET
    """List of email addresses that the email was not sent to."""

    errors: Optional[list[str]] = UNSET


class SuccessfulResponseDict(TypedDict):
    success_count: NotRequired[int]
    fail_count: NotRequired[int]
    failed_recipients: NotRequired[list[str]]
    errors: NotRequired[list[str]]
