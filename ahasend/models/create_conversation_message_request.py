from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .address import Address, AddressDict
from .address_variant_nldmvk import AddressVariantNldmvk, AddressVariantNldmvkDict
from .attachment_aha_send_api_v2_messages_api import (
    AttachmentAhaSendApiV2MessagesApi,
    AttachmentAhaSendApiV2MessagesApiDict,
)
from .enums.sandbox_result import SandboxResultOrStr
from .message_schedule_variant_uffyfm import MessageScheduleVariantUffyfm, MessageScheduleVariantUffyfmDict
from .retention_variant_ammcmx import RetentionVariantAmmcmx, RetentionVariantAmmcmxDict
from .tracking_variant_ujpctq import TrackingVariantUjpctq, TrackingVariantUjpctqDict


class CreateConversationMessageRequest(SdkBaseModel):
    from_: Address = Field(alias="from")
    to: list[Address]
    """This parameter can set the ``To`` header to multiple addresses. The combined to, cc, and bcc recipient count must
    not exceed 50."""

    cc: Optional[list[Address]] = UNSET
    """This parameter can set the ``CC`` header to multiple addresses. Do not include ``cc`` in the headers array. The
    combined to, cc, and bcc recipient count must not exceed 50."""

    bcc: Optional[list[Address]] = UNSET
    """Addresses that get a copy of the message without appearing in any of its headers. The combined to, cc, and bcc
    recipient count must not exceed 50."""

    reply_to: Optional[AddressVariantNldmvk] = UNSET
    """If provided, the reply-to header in headers array must not be provided"""

    subject: str
    """Email subject line"""

    text_content: Optional[str] = UNSET
    """Plain text content. Required if html_content is empty"""

    html_content: Optional[str] = UNSET
    """HTML content. Required if text_content is empty"""

    amp_content: Optional[str] = UNSET
    """AMP HTML content"""

    attachments: Optional[list[AttachmentAhaSendApiV2MessagesApi]] = UNSET
    """File attachments. For inline images, set the attachment's ``content_id`` to a value wrapped in angle brackets
    (e.g. ``<image1@example.com>``) and reference it from ``html_content`` with ``cid:`` (e.g. ``<img
    src="cid:image1@example.com">``)."""

    headers: Optional[dict[str, str]] = UNSET
    """Custom email headers. Each name must be visible ASCII with no space and no colon. ``cc`` and ``reply-to`` headers
    cannot be provided if ``reply_to`` or ``cc`` parameters are provided, message-id will be ignored and automatically
    generated. A ``to`` header is ignored; the ``to`` parameter sets the To header."""

    tags: Optional[list[str]] = UNSET
    """Tags for categorizing messages"""

    sandbox: bool = False
    """If true, the message will be sent to the sandbox environment"""

    sandbox_result: Optional[SandboxResultOrStr] = UNSET
    """The result of the sandbox send"""

    tracking: OptionalNullable[TrackingVariantUjpctq] = UNSET
    """Tracking settings for the message, overrides default account settings"""

    retention: OptionalNullable[RetentionVariantAmmcmx] = UNSET
    """Retention settings for the message, overrides default account settings"""

    schedule: Optional[MessageScheduleVariantUffyfm] = UNSET
    """Schedule for message delivery"""


class CreateConversationMessageRequestDict(TypedDict):
    from_: AddressDict
    to: list[AddressDict]
    cc: NotRequired[list[AddressDict]]
    bcc: NotRequired[list[AddressDict]]
    reply_to: NotRequired[AddressVariantNldmvkDict]
    subject: str
    text_content: NotRequired[str]
    html_content: NotRequired[str]
    amp_content: NotRequired[str]
    attachments: NotRequired[list[AttachmentAhaSendApiV2MessagesApiDict]]
    headers: NotRequired[dict[str, str]]
    tags: NotRequired[list[str]]
    sandbox: NotRequired[bool]
    sandbox_result: NotRequired[SandboxResultOrStr]
    tracking: NotRequired[TrackingVariantUjpctqDict | None]
    retention: NotRequired[RetentionVariantAmmcmxDict | None]
    schedule: NotRequired[MessageScheduleVariantUffyfmDict]
