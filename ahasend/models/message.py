from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import EmailStr, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .delivery_event import DeliveryEvent, DeliveryEventDict
from .enums.direction import DirectionOrStr
from .message_content_parsed_message import MessageContentParsedMessage, MessageContentParsedMessageDict


class Message(SdkBaseModel):
    object_: Literal["message"] = Field(default="message", alias="object")
    """Object type identifier"""

    created_at: RFC3339DateTime
    """When the message was created"""

    updated_at: RFC3339DateTime
    """When the message was last updated"""

    sent_at: RFC3339DateTime | None
    """When the message was sent"""

    delivered_at: RFC3339DateTime | None
    """When the message was delivered"""

    retain_until: RFC3339DateTime
    """When the message data will be purged"""

    direction: DirectionOrStr
    """Message direction"""

    is_bounce_notification: bool
    """Whether this is a bounce notification"""

    bounce_classification: str
    """Classification of bounce if applicable"""

    delivery_attempts: list[DeliveryEvent]
    """List of delivery attempts for this message"""

    message_id: str
    """Message-ID header value"""

    id: UUID | None
    """API-generated message ID"""

    subject: str
    """Message subject"""

    tags: list[str]
    """Tags associated with the message"""

    sender: EmailStr
    """Sender email address"""

    recipient: EmailStr
    """Recipient email address"""

    status: str
    """Current message status"""

    num_attempts: int
    """Number of delivery attempts"""

    click_count: int
    """Number of clicks tracked for this message"""

    open_count: int
    """Number of opens tracked for this message"""

    reference_message_id: int | None
    """ID of the original message (for bounce messages)"""

    domain_id: UUID
    """Domain ID this message was sent from"""

    account_id: UUID
    """Account ID this message belongs to"""

    template_id: UUID | None
    """The transactional template the message was sent from with `Create Template Message
    <https://ahasend.com/docs/api-reference/messages/create-template-message>`__. Null for any other message, including
    SMTP mail, dashboard test sends and messages sent before this field was added. The template may have been deleted
    since."""

    content: Optional[str] = UNSET
    """Original raw email content in RFC822 format. Omitted when message content is unavailable."""

    content_parsed: Optional[MessageContentParsedMessage] = UNSET
    """Parsed message content. Omitted when message content is unavailable."""


class MessageDict(TypedDict):
    object_: Literal["message"]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    sent_at: RFC3339DateTime | None
    delivered_at: RFC3339DateTime | None
    retain_until: RFC3339DateTime
    direction: DirectionOrStr
    is_bounce_notification: bool
    bounce_classification: str
    delivery_attempts: list[DeliveryEventDict]
    message_id: str
    id: UUID | None
    subject: str
    tags: list[str]
    sender: EmailStr
    recipient: EmailStr
    status: str
    num_attempts: int
    click_count: int
    open_count: int
    reference_message_id: int | None
    domain_id: UUID
    account_id: UUID
    template_id: UUID | None
    content: NotRequired[str]
    content_parsed: NotRequired[MessageContentParsedMessageDict]
