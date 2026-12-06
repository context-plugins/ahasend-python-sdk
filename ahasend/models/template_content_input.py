from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class TemplateContentInput(SdkBaseModel):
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

    model_config = ConfigDict(extra="forbid")

    mjml: Optional[str] = UNSET
    """The MJML source. Only for ``advanced`` templates. It is compiled in strict mode, and every problem strict
    validation finds is refused with its line. Images must use full ``https://`` URLs: the API cannot upload files."""

    html: Optional[str] = UNSET
    """The HTML. Only for ``html`` templates; the HTML of a ``simple`` template can be changed only in the dashboard.
    Images and stylesheets must use full ``https://`` URLs: the API cannot upload files."""

    text: OptionalNullable[str] = UNSET
    """The plain text version. Null makes it from the HTML."""

    text_is_custom: Optional[bool] = UNSET
    """Accepted so a read ``content`` can be sent back, and ignored. The text rules decide it."""


class TemplateContentInputDict(TypedDict):
    mjml: NotRequired[str]
    html: NotRequired[str]
    text: NotRequired[str | None]
    text_is_custom: NotRequired[bool]
