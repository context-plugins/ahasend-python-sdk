from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccessDeniedResponse(SdkBaseModel):
    status: Optional[str] = UNSET
    """The reason your request failed."""


class AccessDeniedResponseDict(TypedDict):
    status: NotRequired[str]
