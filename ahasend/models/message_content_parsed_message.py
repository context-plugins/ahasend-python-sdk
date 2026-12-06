from __future__ import annotations

from typing import Any

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .message_attachment import MessageAttachment, MessageAttachmentDict
from .message_content_part import MessageContentPart, MessageContentPartDict


class MessageContentParsedMessage(SdkBaseModel):
    """Parsed message content. Omitted when message content is unavailable."""

    parts: list[MessageContentPart]
    """Array of message content parts (text, HTML, etc.)"""

    attachments: list[MessageAttachment]
    """Array of message attachments"""

    headers: dict[str, Any]
    """Email headers as key-value pairs (values are arrays to handle multiple headers with same name)"""


class MessageContentParsedMessageDict(TypedDict):
    parts: list[MessageContentPartDict]
    attachments: list[MessageAttachmentDict]
    headers: dict[str, Any]
