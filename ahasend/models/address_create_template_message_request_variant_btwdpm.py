from __future__ import annotations

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddressCreateTemplateMessageRequestVariantBtwdpm(SdkBaseModel):
    """If provided, the reply-to header in headers must not be provided. When the request has neither, the template's
    reply-to is used."""

    email: EmailStr
    """The email address. A ``from`` address must be on a domain defined in your account with valid DNS records."""

    name: Optional[str] = UNSET
    """The display name shown with the address. It can hold any Unicode text; the API encodes it for the header. On a
    send with substitutions or a template, a name with non-ASCII text can use ``{{ name }}`` references only; other
    template syntax in it is refused."""


class AddressCreateTemplateMessageRequestVariantBtwdpmDict(TypedDict):
    email: EmailStr
    name: NotRequired[str]
