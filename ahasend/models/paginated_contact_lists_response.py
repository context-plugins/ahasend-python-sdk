from __future__ import annotations

from typing import Literal

from pydantic import ConfigDict, Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .contact_list import ContactList, ContactListDict
from .contact_pagination import ContactPagination, ContactPaginationDict


class PaginatedContactListsResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    object_: Literal["list"] = Field(default="list", alias="object")
    data: list[ContactList]
    pagination: ContactPagination


class PaginatedContactListsResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[ContactListDict]
    pagination: ContactPaginationDict
