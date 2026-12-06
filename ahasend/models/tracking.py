from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class Tracking(SdkBaseModel):
    open: OptionalNullable[bool] = UNSET
    """Whether to track opens"""

    click: OptionalNullable[bool] = UNSET
    """Whether to track clicks"""


class TrackingDict(TypedDict):
    open: NotRequired[bool | None]
    click: NotRequired[bool | None]
