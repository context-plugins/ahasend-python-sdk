from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .template_address_input import TemplateAddressInput, TemplateAddressInputDict
from .template_content_input import TemplateContentInput, TemplateContentInputDict


class UpdateTemplateRequest(SdkBaseModel):
    """Changes to a template. A field left out is not changed or checked, apart from a custom text kept beside a new
    design. Every field but ``name`` goes to the draft, as a dashboard save does, and a draft equal to the published
    copy is not kept. The draft is shared with the dashboard: ``publish: true``, like Publish Template, publishes the
    whole draft, including changes made in the dashboard. ``name`` changes at once, as the last step. The editor never
    changes."""

    model_config = ConfigDict(extra="forbid")

    name: Optional[str] = UNSET
    """Template name. Spaces around it are dropped."""

    subject: OptionalNullable[str] = UNSET
    """The subject. Null or an empty string clears it. Line breaks become spaces and spaces around it are dropped."""

    preheader: OptionalNullable[str] = UNSET
    """The preview text. Null or an empty string clears it. Line breaks become spaces and spaces around it are
    dropped."""

    from_: OptionalNullable[TemplateAddressInput] = Field(default=UNSET, alias="from")
    """The default sender. It replaces the address and the name together, so a missing ``name`` clears the name; the
    reply-to is kept. Null clears the sender and the reply-to. ``email`` must be on a domain of this account with valid
    DNS records that is not paused."""

    reply_to: OptionalNullable[TemplateAddressInput] = UNSET
    """The default reply-to address. Null clears it. It needs a sender, and its ``name`` must be empty."""

    content: Optional[TemplateContentInput] = UNSET
    """The content of a template write. It holds at most one of ``mjml`` and ``html``, and at least one of ``mjml``,
    ``html`` and ``text``. The ``content`` of an ``advanced`` or ``html`` draft, or of the Template when it has no
    draft, can be sent back as it is: an ``mjml`` or ``html`` equal to the current one is held to the size limit but not
    compiled again or held to the HTML checks, and keeps the stored HTML. While a draft exists, the Template's
    ``content`` is the published copy's, and sending it back replaces the draft's design. Leave ``content`` out of a
    write that does not change it. For a ``simple`` template, send back only ``text``: its ``html`` can be changed only
    in the dashboard.

    The text follows these rules:
    - Beside a new ``mjml`` or ``html``, a missing ``text`` keeps the draft's
      text when it is custom, and that text must still render, as a sent
      text must; otherwise, and on a create, it makes the text from the
      new HTML. A null ``text`` makes the text from the new
      HTML, and so does a ``text`` equal to a text made from an earlier
      HTML: the draft's made text, or the published copy's made text when
      the draft does not hold that text as custom. A read ``content`` can
      so be sent back with a changed design. Any other ``text`` is stored
      as made when it equals the text made from the new HTML, and as
      custom otherwise. To keep a made text beside a new design, send the
      design first and the text in a second request.
    - Otherwise a ``text`` equal to the draft's custom text keeps it; one
      equal to the text made from the draft's HTML is stored as made; any
      other is stored as custom. A null ``text`` makes the text again from
      the draft's HTML, and is refused when there is no HTML.

    Line ends written as CRLF are stored as LF, and a blank text is refused. ``mjml``, ``html`` and a custom ``text``
    each have a size limit."""

    publish: bool = False
    """Publish the draft once it is written. With only ``publish: true``, the request publishes the draft."""


class UpdateTemplateRequestDict(TypedDict):
    name: NotRequired[str]
    subject: NotRequired[str | None]
    preheader: NotRequired[str | None]
    from_: NotRequired[TemplateAddressInputDict | None]
    reply_to: NotRequired[TemplateAddressInputDict | None]
    content: NotRequired[TemplateContentInputDict]
    publish: NotRequired[bool]
