from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import ConfigDict, EmailStr, Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status import StatusOrStr
from .enums.validation_status import ValidationStatusOrStr
from .unions.json_value_contact import JsonValueContact, JsonValueContactDict


class ContactListContact(SdkBaseModel):
    """The whole contact. Present only on `GET /v2/accounts/{account_id}/lists/{list_id}/contacts` with
    ``include_contacts=true``."""

    model_config = ConfigDict(extra="forbid")

    object_: Literal["contact"] = Field(default="contact", alias="object")
    """Object type identifier"""

    id: UUID
    """Unique identifier for the contact"""

    created_at: RFC3339DateTime
    """When the contact was created"""

    updated_at: RFC3339DateTime
    """When the contact was last updated"""

    email: EmailStr
    """Normalized contact email address"""

    first_name: str
    last_name: str
    status: StatusOrStr
    status_reason: str
    unsubscribed: bool
    unsubscribed_at: RFC3339DateTime | None
    attributes: dict[str, JsonValueContact]
    validation_status: ValidationStatusOrStr
    last_validated_at: RFC3339DateTime | None


class ContactListContactDict(TypedDict):
    object_: Literal["contact"]
    id: UUID
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    email: EmailStr
    first_name: str
    last_name: str
    status: StatusOrStr
    status_reason: str
    unsubscribed: bool
    unsubscribed_at: RFC3339DateTime | None
    attributes: dict[str, JsonValueContactDict]
    validation_status: ValidationStatusOrStr
    last_validated_at: RFC3339DateTime | None
