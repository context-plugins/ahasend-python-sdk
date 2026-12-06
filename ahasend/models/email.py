from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .contact_aha_send_email_api import ContactAhaSendEmailApi, ContactAhaSendEmailApiDict
from .content import Content, ContentDict


class Email(SdkBaseModel):
    from_: ContactAhaSendEmailApi = Field(alias="from")
    recipients: list[ContactAhaSendEmailApi]
    """Specifies the list of recipients to which message will be sent."""

    content: Content


class EmailDict(TypedDict):
    from_: ContactAhaSendEmailApiDict
    recipients: list[ContactAhaSendEmailApiDict]
    content: ContentDict
