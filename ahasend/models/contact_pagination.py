from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ContactPagination(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    has_more: bool
    """Whether another page exists in the requested direction"""

    next_cursor: str | None
    """Pass as ``after`` to fetch the next page"""

    previous_cursor: str | None
    """Pass as ``before`` to fetch the previous page"""


class ContactPaginationDict(TypedDict):
    has_more: bool
    next_cursor: str | None
    previous_cursor: str | None
