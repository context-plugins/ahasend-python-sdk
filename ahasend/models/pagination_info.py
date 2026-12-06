from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PaginationInfo(SdkBaseModel):
    has_more: bool
    """Whether more items exist after the last item of this page"""

    next_cursor: Optional[str] = UNSET
    """Pass as ``after`` to fetch the next page"""

    previous_cursor: Optional[str] = UNSET
    """Pass as ``before`` to fetch the previous page; absent on a ``before`` page when the start of the list has been
    reached"""


class PaginationInfoDict(TypedDict):
    has_more: bool
    next_cursor: NotRequired[str]
    previous_cursor: NotRequired[str]
