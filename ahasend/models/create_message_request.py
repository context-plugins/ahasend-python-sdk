from __future__ import annotations

from typing import Any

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
from .recipient import Recipient, RecipientDict
from .retention_variant_ammcmx import RetentionVariantAmmcmx, RetentionVariantAmmcmxDict
from .tracking_variant_ujpctq import TrackingVariantUjpctq, TrackingVariantUjpctqDict


class CreateMessageRequest(SdkBaseModel):
    from_: Address = Field(alias="from")
    recipients: list[Recipient]
    """This does not set the To header to multiple addresses, it sends a separate message for each recipient"""

    reply_to: Optional[AddressVariantNldmvk] = UNSET
    """If provided, the reply-to header in headers array must not be provided"""

    subject: str
    """Email subject line.

    A ``{{ variable }}`` in a subject resolves, whatever else the subject contains -- an emoji or an accented character
    included -- for every recipient whose message carries substitutions, the request's own ``substitutions`` or that
    recipient's. A recipient with neither is sent nothing to render, so their subject arrives exactly as written, braces
    and all.

    Pad the braces with ordinary spaces: a variable written with non-ASCII whitespace inside them is not reliably
    recognised.

    On a subject that is being resolved and carries an emoji or an accented character, template syntax other than a
    variable -- ``{% ... %}``, ``{# ... #}`` or an unclosed brace -- is rejected. A substitution value is rejected for
    any of ``{{``, ``{%`` or ``{#``, a ``{{ ... }}`` included, and so is a subject whose values combine into one of
    them."""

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
    """Custom email headers. Each name must be visible ASCII with no space and no colon. reply-to header cannot be
    provided if reply_to is provided, message-id will be ignored and automatically generated"""

    substitutions: Optional[dict[str, Any]] = UNSET
    """Global substitutions, recipient substitutions override global. In the HTML and AMP bodies, values are
    HTML-escaped; write ``{{ name|safe }}`` to insert a value as HTML. The subject, the headers and the text body get
    values as they are."""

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


class CreateMessageRequestDict(TypedDict):
    from_: AddressDict
    recipients: list[RecipientDict]
    reply_to: NotRequired[AddressVariantNldmvkDict]
    subject: str
    text_content: NotRequired[str]
    html_content: NotRequired[str]
    amp_content: NotRequired[str]
    attachments: NotRequired[list[AttachmentAhaSendApiV2MessagesApiDict]]
    headers: NotRequired[dict[str, str]]
    substitutions: NotRequired[dict[str, Any]]
    tags: NotRequired[list[str]]
    sandbox: NotRequired[bool]
    sandbox_result: NotRequired[SandboxResultOrStr]
    tracking: NotRequired[TrackingVariantUjpctqDict | None]
    retention: NotRequired[RetentionVariantAmmcmxDict | None]
    schedule: NotRequired[MessageScheduleVariantUffyfmDict]
