from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccessDeniedResponseError(SdkBaseModel):
    status: Optional[str] = UNSET
    """The reason your request failed."""


class AccessDeniedResponseErrorDict(TypedDict):
    status: NotRequired[str]
