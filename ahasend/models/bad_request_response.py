from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BadRequestResponse(SdkBaseModel):
    status: Optional[str] = UNSET


class BadRequestResponseDict(TypedDict):
    status: NotRequired[str]
