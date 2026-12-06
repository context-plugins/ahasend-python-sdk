from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class Retention(SdkBaseModel):
    metadata: OptionalNullable[int] = UNSET
    """Number of days to retain metadata"""

    data: OptionalNullable[int] = UNSET
    """Number of days to retain data"""


class RetentionDict(TypedDict):
    metadata: NotRequired[int | None]
    data: NotRequired[int | None]
