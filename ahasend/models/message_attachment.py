from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MessageAttachment(SdkBaseModel):
    filename: str
    """Original filename of the attachment"""

    content: str
    """Base64 encoded attachment content"""

    content_type: str
    """MIME content type of the attachment"""

    content_id: str
    """Content-ID for inline attachments"""


class MessageAttachmentDict(TypedDict):
    filename: str
    content: str
    content_type: str
    content_id: str
