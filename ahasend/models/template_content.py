from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TemplateContent(SdkBaseModel):
    """A template's content. A key that does not apply to the template's editor is left out, and so are ``mjml``,
    ``html`` and ``text`` when they are empty."""

    mjml: Optional[str] = UNSET
    """The MJML source. Only for ``advanced`` templates."""

    html: Optional[str] = UNSET
    """The HTML of an ``html`` template, or the HTML made from the design of a ``simple`` template."""

    text: Optional[str] = UNSET
    """The plain text version of the email."""

    text_is_custom: bool
    """Whether the text was written rather than made from the HTML. A text made from the HTML is made again whenever the
    design changes."""


class TemplateContentDict(TypedDict):
    mjml: NotRequired[str]
    html: NotRequired[str]
    text: NotRequired[str]
    text_is_custom: bool
