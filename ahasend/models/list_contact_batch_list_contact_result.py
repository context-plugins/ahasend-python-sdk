from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import ConfigDict, EmailStr, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .contact_list_contact import ContactListContact, ContactListContactDict
from .embedded_contact_list_list_contact import EmbeddedContactListListContact, EmbeddedContactListListContactDict
from .enums.subscription_status import SubscriptionStatusOrStr


class ListContactBatchListContactResult(SdkBaseModel):
    """The membership, present on ``added`` and on ``already_member``, where it is the row as it stands."""

    model_config = ConfigDict(extra="forbid")

    object_: Literal["list_contact"] = Field(default="list_contact", alias="object")
    """Object type identifier"""

    list_id: UUID
    """The list this membership is on"""

    contact_id: UUID
    """The contact this membership belongs to"""

    email: EmailStr
    """The contact's normalized email address"""

    subscription_status: SubscriptionStatusOrStr
    """Per-list consent, independent of the contact's account-wide ``unsubscribed`` flag. ``complained`` is the mailbox
    provider's verdict and is never writable."""

    subscribed_at: RFC3339DateTime | None
    """When consent was given. Set when the membership becomes ``confirmed`` and left alone afterwards, so it records
    when consent was given rather than when it was last re-asserted."""

    unsubscribed_at: RFC3339DateTime | None
    """When the membership became ``unsubscribed``, or when the complaint landed for a ``complained`` membership.
    Cleared when the membership becomes ``confirmed`` again."""

    created_at: RFC3339DateTime
    """When the membership was created"""

    updated_at: RFC3339DateTime
    """When the membership was last updated"""

    contact: Optional[ContactListContact] = UNSET
    """The whole contact. Present only on `GET /v2/accounts/{account_id}/lists/{list_id}/contacts` with
    ``include_contacts=true``."""

    list_: Optional[EmbeddedContactListListContact] = Field(default=UNSET, alias="list")
    """The list this membership is on. Present only on `GET /v2/accounts/{account_id}/contacts/{id_or_email}/lists`."""


class ListContactBatchListContactResultDict(TypedDict):
    object_: Literal["list_contact"]
    list_id: UUID
    contact_id: UUID
    email: EmailStr
    subscription_status: SubscriptionStatusOrStr
    subscribed_at: RFC3339DateTime | None
    unsubscribed_at: RFC3339DateTime | None
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    contact: NotRequired[ContactListContactDict]
    list_: NotRequired[EmbeddedContactListListContactDict]
