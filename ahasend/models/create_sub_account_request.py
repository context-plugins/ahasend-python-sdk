from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class CreateSubAccountRequest(SdkBaseModel):
    name: str
    """Human-readable name for the sub account; leading and trailing whitespace is trimmed and the result must not be
    blank"""

    website: str
    """Account website. A domain such as ``acme.com``, or an http(s) URL such as ``https://acme.com``, which is reduced
    to its host before it is stored"""

    monthly_credit: int = 0
    """Optional monthly cap; 0 means no cap"""


class CreateSubAccountRequestDict(TypedDict):
    name: str
    website: str
    monthly_credit: NotRequired[int]
