from __future__ import annotations

from uuid import UUID

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class BatchAddListContactInput(SdkBaseModel):
    """Names exactly one of ``email`` or ``id``; a null names neither. No contact is created here.

    None of that is a request-level rejection, which is why it is stated here rather than constrained above: an entry
    that names neither identifier, names both, or carries any other property is reported ``invalid`` at its own position
    inside a 200, and one naming nobody in this account is reported ``not_found``."""

    email: OptionalNullable[EmailStr] = UNSET
    """Contact email; trimmed and lowercased before duplicates are counted"""

    id: OptionalNullable[UUID] = UNSET
    """Contact ID"""


class BatchAddListContactInputDict(TypedDict):
    email: NotRequired[EmailStr | None]
    id: NotRequired[UUID | None]
