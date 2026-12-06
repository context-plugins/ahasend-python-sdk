from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BadRequestResponseError(SdkBaseModel):
    status: Optional[str] = UNSET


class BadRequestResponseErrorDict(TypedDict):
    status: NotRequired[str]
