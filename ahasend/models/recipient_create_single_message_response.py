from __future__ import annotations

from typing import Any

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecipientCreateSingleMessageResponse(SdkBaseModel):
    email: EmailStr
    """Recipient email address"""

    name: str
    """Display name for the recipient. It can hold any Unicode text; the API encodes it for the header. On a send with
    substitutions or a template, a name with non-ASCII text can use ``{{ name }}`` references only; other template
    syntax in it is refused."""

    substitutions: Optional[dict[str, Any]] = UNSET
    """Substitution data for the recipient. Used with jinja2 templating language for dynamic content. In the HTML and
    AMP bodies, values are HTML-escaped; write ``{{ name|safe }}`` to insert a value as HTML. The subject, the headers
    and the text body get values as they are. On a template send, to fill a ``list`` variable, send an array; the
    template's ``variables`` show the fields each element needs."""


class RecipientCreateSingleMessageResponseDict(TypedDict):
    email: EmailStr
    name: str
    substitutions: NotRequired[dict[str, Any]]
