from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SuspendSubAccountRequest(SdkBaseModel):
    reason: str
    """Reason for the pause. When this call starts the pause, the dashboard of the sub account shows it as a note."""


class SuspendSubAccountRequestDict(TypedDict):
    reason: str
