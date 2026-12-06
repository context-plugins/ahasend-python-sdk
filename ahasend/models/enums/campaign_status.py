from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CampaignStatus(str, Enum):
    """Where the campaign is in its life. Only a ``draft`` can be changed or deleted.

    - ``draft``: being prepared.
    - ``validating``: scheduled, and its lists are being checked.
    - ``waiting_for_review``: held for a review before it sends.
    - ``scheduled``: accepted, waiting for its send time.
    - ``sending``: sending now.
    - ``paused``: sending stopped for now; ``status_reason`` says why.
    - ``sent``: every message was sent.
    - ``canceled``: stopped before it finished; ``status_reason`` says why.
    - ``failed``: could not be sent; ``status_reason`` says why."""

    DRAFT = "draft"
    VALIDATING = "validating"
    WAITING_FOR_REVIEW = "waiting_for_review"
    SCHEDULED = "scheduled"
    SENDING = "sending"
    PAUSED = "paused"
    SENT = "sent"
    CANCELED = "canceled"
    FAILED = "failed"

    __str__ = str.__str__


CampaignStatusOrStr: TypeAlias = Annotated[CampaignStatus | str, open_enum_validator(CampaignStatus)]
