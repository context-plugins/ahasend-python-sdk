from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class EmbeddedContactList(SdkBaseModel):
    """The list as a membership carries it: a ``contact_list`` without ``contact_count``, which no membership read pays
    for."""

    model_config = ConfigDict(extra="forbid")

    object_: Literal["contact_list"] = Field(default="contact_list", alias="object")
    """Object type identifier"""

    id: UUID
    """Unique identifier for the list"""

    created_at: RFC3339DateTime
    """When the list was created"""

    updated_at: RFC3339DateTime
    """When the list was last updated"""

    name: str
    """List name; names are not unique within an account"""

    description: str
    """Free-text description; empty when none was given"""

    tags: list[str]
    """Always present; an empty array when the list carries no tags"""


class EmbeddedContactListDict(TypedDict):
    object_: Literal["contact_list"]
    id: UUID
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    name: str
    description: str
    tags: list[str]
