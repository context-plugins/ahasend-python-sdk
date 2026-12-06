from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactAhaSendEmailApi(SdkBaseModel):
    email: str
    name: Optional[str] = UNSET


class ContactAhaSendEmailApiDict(TypedDict):
    email: str
    name: NotRequired[str]
