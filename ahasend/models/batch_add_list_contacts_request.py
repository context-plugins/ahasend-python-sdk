from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_add_list_contact_input import BatchAddListContactInput, BatchAddListContactInputDict


class BatchAddListContactsRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    data: list[BatchAddListContactInput]


class BatchAddListContactsRequestDict(TypedDict):
    data: list[BatchAddListContactInputDict]
