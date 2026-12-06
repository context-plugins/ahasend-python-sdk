from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateSubAccountRequestUpdateSubAccount(SdkBaseModel):
    website: str


class UpdateSubAccountRequestUpdateSubAccountDict(TypedDict):
    website: str
