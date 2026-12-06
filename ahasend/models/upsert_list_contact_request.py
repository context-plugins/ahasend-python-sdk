from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .enums.subscription_status_upsert_list_contact_request import SubscriptionStatusUpsertListContactRequestOrStr


class UpsertListContactRequest(SdkBaseModel):
    """Names at most ``subscription_status``. An empty object is legal and names no status: on a new membership that
    means ``confirmed``, and on one that already exists it leaves the stored status exactly as it is. A property that is
    not writable is rejected with 400 naming it."""

    model_config = ConfigDict(extra="forbid")

    subscription_status: OptionalNullable[SubscriptionStatusUpsertListContactRequestOrStr] = UNSET
    """Null and omission are one case and name no status. ``complained`` is the mailbox provider's verdict rather than
    the caller's and is rejected with 400."""


class UpsertListContactRequestDict(TypedDict):
    subscription_status: NotRequired[SubscriptionStatusUpsertListContactRequestOrStr | None]
