from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SubscriptionStatusUpsertListContactRequest(str, Enum):
    """Null and omission are one case and name no status. ``complained`` is the mailbox provider's verdict rather than
    the caller's and is rejected with 400."""

    CONFIRMED = "confirmed"
    UNCONFIRMED = "unconfirmed"
    UNSUBSCRIBED = "unsubscribed"

    __str__ = str.__str__


SubscriptionStatusUpsertListContactRequestOrStr: TypeAlias = Annotated[
    SubscriptionStatusUpsertListContactRequest | str, open_enum_validator(SubscriptionStatusUpsertListContactRequest)
]
