from __future__ import annotations

from pydantic import ConfigDict, EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .enums.status_create_contact_request import StatusCreateContactRequestOrStr
from .unions.canonical_contact_attribute_value import CanonicalContactAttributeValue, CanonicalContactAttributeValueDict


class CreateContactRequest(SdkBaseModel):
    """Creates an account-global contact without list membership. Writable attribute keys and types are derived from
    definitions managed in the dashboard. Validation metadata, membership, and activity are not writable."""

    model_config = ConfigDict(extra="forbid")

    email: EmailStr
    """Contact email; trimmed and lowercased before persistence"""

    first_name: OptionalNullable[str] = UNSET
    last_name: OptionalNullable[str] = UNSET
    status: OptionalNullable[StatusCreateContactRequestOrStr] = UNSET
    """Defaults to ``enabled`` when omitted or null"""

    status_reason: OptionalNullable[str] = UNSET
    unsubscribed: OptionalNullable[bool] = UNSET
    """Only ``true`` creates an initial UTC unsubscription timestamp"""

    attributes: OptionalNullable[dict[str, CanonicalContactAttributeValue]] = UNSET
    """Values are validated against dashboard-managed account attribute definitions. Attribute members cannot be
    null."""


class CreateContactRequestDict(TypedDict):
    email: EmailStr
    first_name: NotRequired[str | None]
    last_name: NotRequired[str | None]
    status: NotRequired[StatusCreateContactRequestOrStr | None]
    status_reason: NotRequired[str | None]
    unsubscribed: NotRequired[bool | None]
    attributes: NotRequired[dict[str, CanonicalContactAttributeValueDict] | None]
