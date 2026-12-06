from __future__ import annotations

from typing import Literal

from pydantic import ConfigDict, Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .contact import Contact, ContactDict
from .contact_pagination import ContactPagination, ContactPaginationDict


class PaginatedContactsResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    object_: Literal["list"] = Field(default="list", alias="object")
    data: list[Contact]
    pagination: ContactPagination


class PaginatedContactsResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[ContactDict]
    pagination: ContactPaginationDict
