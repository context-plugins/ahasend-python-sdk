from __future__ import annotations

from typing import Literal

from pydantic import ConfigDict, Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .contact_pagination import ContactPagination, ContactPaginationDict
from .list_contact import ListContact, ListContactDict


class PaginatedListContactsResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    object_: Literal["list"] = Field(default="list", alias="object")
    data: list[ListContact]
    pagination: ContactPagination


class PaginatedListContactsResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[ListContactDict]
    pagination: ContactPaginationDict
