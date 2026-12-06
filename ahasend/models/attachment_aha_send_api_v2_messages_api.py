from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttachmentAhaSendApiV2MessagesApi(SdkBaseModel):
    base64: bool = False
    """If true, data must be encoded using base64. Otherwise, data will be interpreted as UTF-8"""

    data: str
    """Either plaintext or base64 encoded attachment data (depending on base64 field)"""

    content_type: str
    """The MIME type of the attachment"""

    content_disposition: Optional[str] = UNSET
    """The disposition of the attachment"""

    content_id: Optional[str] = UNSET
    """Content-ID that lets you reference this attachment as an inline image from your HTML.

    The value **must be wrapped in angle brackets**, matching the MIME ``Content-ID`` header format — for example
    ``"<image1@example.com>"``. Reference it from ``html_content`` **without** the brackets, e.g. ``<img
    src="cid:image1@example.com">``.

    If the angle brackets are omitted, the file is delivered as a regular (downloadable) attachment instead of rendering
    inline."""

    file_name: str
    """The filename of the attachment"""


class AttachmentAhaSendApiV2MessagesApiDict(TypedDict):
    base64: NotRequired[bool]
    data: str
    content_type: str
    content_disposition: NotRequired[str]
    content_id: NotRequired[str]
    file_name: str
