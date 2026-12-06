from __future__ import annotations

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddressCreateTemplateMessageRequest(SdkBaseModel):
    """The sender. Leave it out to send from the template's default sender. A ``from`` given here is used even when the
    template has a default sender, and it must have an ``email``."""

    email: EmailStr
    """The email address. A ``from`` address must be on a domain defined in your account with valid DNS records."""

    name: Optional[str] = UNSET
    """The display name shown with the address. It can hold any Unicode text; the API encodes it for the header. On a
    send with substitutions or a template, a name with non-ASCII text can use ``{{ name }}`` references only; other
    template syntax in it is refused."""


class AddressCreateTemplateMessageRequestDict(TypedDict):
    email: EmailStr
    name: NotRequired[str]
