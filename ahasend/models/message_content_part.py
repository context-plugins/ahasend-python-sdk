from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MessageContentPart(SdkBaseModel):
    content_type: str
    """MIME content type (e.g., "text/plain", "text/html")"""

    content: str
    """The actual content for this part"""


class MessageContentPartDict(TypedDict):
    content_type: str
    content: str
