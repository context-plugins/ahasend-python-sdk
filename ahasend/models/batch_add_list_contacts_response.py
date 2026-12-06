from __future__ import annotations

from typing import Literal

from pydantic import ConfigDict, Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_list_contact_result import BatchListContactResult, BatchListContactResultDict


class BatchAddListContactsResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    object_: Literal["list"] = Field(default="list", alias="object")
    added: int
    """Entries whose membership this request created"""

    skipped: int
    """Entries reported ``already_member``"""

    failed: int
    """Entries reported ``not_found`` or ``invalid``"""

    data: list[BatchListContactResult]


class BatchAddListContactsResponseDict(TypedDict):
    object_: Literal["list"]
    added: int
    skipped: int
    failed: int
    data: list[BatchListContactResultDict]
