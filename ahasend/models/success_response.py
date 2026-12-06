from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SuccessResponse(SdkBaseModel):
    message: str
    """Success message"""


class SuccessResponseDict(TypedDict):
    message: str
