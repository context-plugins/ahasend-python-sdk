from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Bounce(SdkBaseModel):
    classification: str
    """Bounce classification"""

    count: int
    """Number of bounces"""


class BounceDict(TypedDict):
    classification: str
    count: int
