from __future__ import annotations

from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .address_create_template_message_request import (
    AddressCreateTemplateMessageRequest,
    AddressCreateTemplateMessageRequestDict,
)
from .address_create_template_message_request_variant_btwdpm import (
    AddressCreateTemplateMessageRequestVariantBtwdpm,
    AddressCreateTemplateMessageRequestVariantBtwdpmDict,
)
from .attachment_aha_send_api_v2_messages_api import (
    AttachmentAhaSendApiV2MessagesApi,
    AttachmentAhaSendApiV2MessagesApiDict,
)
from .enums.sandbox_result import SandboxResultOrStr
from .message_schedule_variant_uffyfm import MessageScheduleVariantUffyfm, MessageScheduleVariantUffyfmDict
from .recipient import Recipient, RecipientDict
from .retention_variant_ammcmx import RetentionVariantAmmcmx, RetentionVariantAmmcmxDict
from .tracking_variant_ujpctq import TrackingVariantUjpctq, TrackingVariantUjpctqDict


class CreateTemplateMessageRequest(SdkBaseModel):
    template_id: UUID
    """The ID of one of this account's transactional templates. List Templates returns the IDs."""

    from_: Optional[AddressCreateTemplateMessageRequest] = Field(default=UNSET, alias="from")
    """The sender. Leave it out to send from the template's default sender. A ``from`` given here is used even when the
    template has a default sender, and it must have an ``email``."""

    recipients: list[Recipient]
    """Each recipient gets a separate message. This does not set the To header to more than one address.

    A recipient's ``substitutions`` hold its values for the template's variables. They are the only place for these
    values. To fill a ``list`` variable, send an array; the template's ``variables`` show the fields each element
    needs."""

    reply_to: Optional[AddressCreateTemplateMessageRequestVariantBtwdpm] = UNSET
    """If provided, the reply-to header in headers must not be provided. When the request has neither, the template's
    reply-to is used."""

    subject: Optional[str] = UNSET
    """Email subject line. When it is left out, empty or only spaces, the template's published subject is used.

    A ``{{ variable }}`` in the subject, yours or the template's, resolves for every recipient from that recipient's
    ``substitutions`` and the reserved variables, whatever else the subject contains -- an emoji or an accented
    character included. A variable with no value becomes empty.

    Pad the braces with ordinary spaces: a variable written with non-ASCII whitespace inside them is not reliably
    recognised.

    On a subject that carries a ``{{ variable }}`` and an emoji or an accented character, template syntax other than a
    variable -- ``{% ... %}``, ``{# ... #}`` or an unclosed brace -- is rejected. A substitution value is rejected for
    any of ``{{``, ``{%`` or ``{#``, a ``{{ ... }}`` included, and so is a subject whose values combine into one of
    them."""

    attachments: Optional[list[AttachmentAhaSendApiV2MessagesApi]] = UNSET
    """File attachments. For an inline image, set the attachment's ``content_id`` to a value wrapped in angle brackets
    (e.g. ``<image1@example.com>``). The template's HTML can then show it with ``cid:`` (e.g. ``<img
    src="cid:image1@example.com">``)."""

    headers: Optional[dict[str, str]] = UNSET
    """Custom email headers. Each name must be visible ASCII with no space and no colon. reply-to header cannot be
    provided if reply_to is provided, message-id will be ignored and automatically generated.

    A ``{{ variable }}`` in a value resolves from the recipient's ``substitutions`` and the reserved variables. On a
    template whose design uses ``unsubscribe_url``, a ``List-Unsubscribe`` or ``List-Unsubscribe-Post`` header given
    here is dropped."""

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


class CreateTemplateMessageRequestDict(TypedDict):
    template_id: UUID
    from_: NotRequired[AddressCreateTemplateMessageRequestDict]
    recipients: list[RecipientDict]
    reply_to: NotRequired[AddressCreateTemplateMessageRequestVariantBtwdpmDict]
    subject: NotRequired[str]
    attachments: NotRequired[list[AttachmentAhaSendApiV2MessagesApiDict]]
    headers: NotRequired[dict[str, str]]
    tags: NotRequired[list[str]]
    sandbox: NotRequired[bool]
    sandbox_result: NotRequired[SandboxResultOrStr]
    tracking: NotRequired[TrackingVariantUjpctqDict | None]
    retention: NotRequired[RetentionVariantAmmcmxDict | None]
    schedule: NotRequired[MessageScheduleVariantUffyfmDict]
