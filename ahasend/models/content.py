from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attachment import Attachment, AttachmentDict
from .contact_aha_send_email_api import ContactAhaSendEmailApi, ContactAhaSendEmailApiDict


class Content(SdkBaseModel):
    subject: str
    text_body: Optional[str] = UNSET
    """Plaintext body of the email"""

    html_body: Optional[str] = UNSET
    """HTML body of the email"""

    attachments: Optional[list[Attachment]] = UNSET
    reply_to: Optional[ContactAhaSendEmailApi] = UNSET
    headers: Optional[dict[str, str]] = UNSET
    """Specify arbitary headers."""


class ContentDict(TypedDict):
    subject: str
    text_body: NotRequired[str]
    html_body: NotRequired[str]
    attachments: NotRequired[list[AttachmentDict]]
    reply_to: NotRequired[ContactAhaSendEmailApiDict]
    headers: NotRequired[dict[str, str]]
