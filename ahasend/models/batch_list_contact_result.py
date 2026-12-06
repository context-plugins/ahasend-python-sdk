from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.outcome_aha_send_api_v2_lists_api import OutcomeAhaSendApiV2ListsApiOrStr
from .list_contact_batch_list_contact_result import (
    ListContactBatchListContactResult,
    ListContactBatchListContactResultDict,
)


class BatchListContactResult(SdkBaseModel):
    """One entry's outcome. ``position`` is the entry's index in the request array and the only handle an entry that
    named no single identifier carries."""

    model_config = ConfigDict(extra="forbid")

    position: int
    email: Optional[str] = UNSET
    """The normalized input email, echoed only when the entry named one identifier and it decoded to a non-empty string.
    An entry whose ``email`` was not a string or was empty once trimmed, and one naming both identifiers, carry
    ``position`` alone."""

    id: Optional[UUID] = UNSET
    """The input contact ID, echoed only when the entry named one that parsed as a UUID."""

    outcome: OutcomeAhaSendApiV2ListsApiOrStr
    """``added`` created the membership, ``already_member`` found one and left it untouched whatever its status,
    ``not_found`` matched no contact in this account, and ``invalid`` was decidable from the payload alone."""

    membership: Optional[ListContactBatchListContactResult] = UNSET
    """The membership, present on ``added`` and on ``already_member``, where it is the row as it stands."""

    reason: Optional[str] = UNSET
    """Caller-safe reason present only on ``not_found`` and ``invalid``"""


class BatchListContactResultDict(TypedDict):
    position: int
    email: NotRequired[str]
    id: NotRequired[UUID]
    outcome: OutcomeAhaSendApiV2ListsApiOrStr
    membership: NotRequired[ListContactBatchListContactResultDict]
    reason: NotRequired[str]
