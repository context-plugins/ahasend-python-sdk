from __future__ import annotations

from typing import Literal

from pydantic import ConfigDict, Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_contact_result import BatchContactResult, BatchContactResultDict


class BatchUpsertContactsResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    object_: Literal["list"] = Field(default="list", alias="object")
    created: int
    updated: int
    failed: int
    data: list[BatchContactResult]


class BatchUpsertContactsResponseDict(TypedDict):
    object_: Literal["list"]
    created: int
    updated: int
    failed: int
    data: list[BatchContactResultDict]
