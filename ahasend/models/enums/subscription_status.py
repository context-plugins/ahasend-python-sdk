from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SubscriptionStatus(str, Enum):
    """Per-list consent, independent of the contact's account-wide ``unsubscribed`` flag. ``complained`` is the mailbox
    provider's verdict and is never writable."""

    UNCONFIRMED = "unconfirmed"
    CONFIRMED = "confirmed"
    UNSUBSCRIBED = "unsubscribed"
    COMPLAINED = "complained"

    __str__ = str.__str__


SubscriptionStatusOrStr: TypeAlias = Annotated[SubscriptionStatus | str, open_enum_validator(SubscriptionStatus)]
