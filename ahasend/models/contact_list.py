from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class ContactList(SdkBaseModel):
    """A static, private, single opt-in container of contacts, and the unit a campaign targets."""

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

    contact_count: int
    """The list's subscribers: the members a campaign to this list would reach. A member counts when its membership is
    ``confirmed`` and the contact is enabled, not unsubscribed from everything, and not found invalid by validation. It
    is the same number the dashboard shows."""


class ContactListDict(TypedDict):
    object_: Literal["contact_list"]
    id: UUID
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    name: str
    description: str
    tags: list[str]
    contact_count: int
