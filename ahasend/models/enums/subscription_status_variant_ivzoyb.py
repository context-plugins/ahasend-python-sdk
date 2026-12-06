from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SubscriptionStatusVariantIvzoyb(str, Enum):
    UNCONFIRMED = "unconfirmed"
    CONFIRMED = "confirmed"
    UNSUBSCRIBED = "unsubscribed"
    COMPLAINED = "complained"

    __str__ = str.__str__


SubscriptionStatusVariantIvzoybOrStr: TypeAlias = Annotated[
    SubscriptionStatusVariantIvzoyb | str, open_enum_validator(SubscriptionStatusVariantIvzoyb)
]
