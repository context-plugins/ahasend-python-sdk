from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aha_send_api_v2_messages_api import StatusAhaSendApiV2MessagesApiOrStr
from .message_schedule_create_single_message_response import (
    MessageScheduleCreateSingleMessageResponse,
    MessageScheduleCreateSingleMessageResponseDict,
)
from .recipient_create_single_message_response import (
    RecipientCreateSingleMessageResponse,
    RecipientCreateSingleMessageResponseDict,
)


class CreateSingleMessageResponse(SdkBaseModel):
    object_: Literal["message"] = Field(default="message", alias="object")
    """Object type identifier"""

    id: str | None
    """Message ID (null if the message was not sent)"""

    recipient: RecipientCreateSingleMessageResponse
    status: StatusAhaSendApiV2MessagesApiOrStr
    """Status of the message"""

    error: str | None
    """Error message if the message was not sent"""

    schedule: Optional[MessageScheduleCreateSingleMessageResponse] = UNSET
    """Provided if the request contained a schedule"""


class CreateSingleMessageResponseDict(TypedDict):
    object_: Literal["message"]
    id: str | None
    recipient: RecipientCreateSingleMessageResponseDict
    status: StatusAhaSendApiV2MessagesApiOrStr
    error: str | None
    schedule: NotRequired[MessageScheduleCreateSingleMessageResponseDict]
