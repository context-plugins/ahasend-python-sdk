from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ErrorResponseError(SdkBaseModel):
    """Human-readable API error. The server currently sends no stable machine error code. In particular, clients must
    not parse ``message`` to distinguish IP-allow-list, scope, ownership, plan, self-lockout, suppression-duplicate, or
    other errors that share an HTTP status.
    """

    message: str
    """Error description"""


class ErrorResponseErrorDict(TypedDict):
    message: str
