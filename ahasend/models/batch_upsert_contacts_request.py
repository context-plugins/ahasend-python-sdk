from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_upsert_contact_input import BatchUpsertContactInput, BatchUpsertContactInputDict


class BatchUpsertContactsRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    data: list[BatchUpsertContactInput]


class BatchUpsertContactsRequestDict(TypedDict):
    data: list[BatchUpsertContactInputDict]
