from __future__ import annotations

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TemplateAddressInput(SdkBaseModel):
    """An address in a template write, in the shape a Template answers it."""

    email: EmailStr
    """The email address."""

    name: Optional[str] = UNSET
    """The display name."""


class TemplateAddressInputDict(TypedDict):
    email: EmailStr
    name: NotRequired[str]
