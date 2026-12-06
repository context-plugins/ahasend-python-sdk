from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Attachment(SdkBaseModel):
    data: str
    """The attachment data. If the base64 field is true, this data must be encoded using base64. Otherwise, it will be
    interpreted as UTF-8."""

    base64: Optional[bool] = UNSET
    """If set to true, data needs to be encoded using base64. Otherwise data will be interpreted as UTF-8."""

    content_type: str
    content_id: Optional[str] = UNSET
    """If specified, this attachment will be added as an inline attachment and a multipart/related MIME container will
    be generated in the message to hold it and the textual content."""

    file_name: str


class AttachmentDict(TypedDict):
    data: str
    base64: NotRequired[bool]
    content_type: str
    content_id: NotRequired[str]
    file_name: str
