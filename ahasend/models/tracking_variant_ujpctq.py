from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class TrackingVariantUjpctq(SdkBaseModel):
    """Tracking settings for the message, overrides default account settings"""

    open: OptionalNullable[bool] = UNSET
    """Whether to track opens"""

    click: OptionalNullable[bool] = UNSET
    """Whether to track clicks"""


class TrackingVariantUjpctqDict(TypedDict):
    open: NotRequired[bool | None]
    click: NotRequired[bool | None]
