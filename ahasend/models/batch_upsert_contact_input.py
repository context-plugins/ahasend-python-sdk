from __future__ import annotations

from typing import Any

from pydantic import ConfigDict, EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .enums.status import StatusOrStr


class BatchUpsertContactInput(SdkBaseModel):
    """One create-or-update input. On update, omitted or null scalar fields leave stored values unchanged. On create,
    omitted or null fields use the same defaults as ``CreateContactRequest``. A present attributes object is merged and
    null attribute members remove existing keys."""

    model_config = ConfigDict(extra="forbid")

    email: EmailStr
    """Contact email; trimmed and lowercased before duplicate classification"""

    first_name: OptionalNullable[str] = UNSET
    last_name: OptionalNullable[str] = UNSET
    status: OptionalNullable[StatusOrStr] = UNSET
    status_reason: OptionalNullable[str] = UNSET
    unsubscribed: OptionalNullable[bool] = UNSET
    attributes: OptionalNullable[dict[str, Any]] = UNSET
    """A present object is merged; null members remove existing keys."""


class BatchUpsertContactInputDict(TypedDict):
    email: EmailStr
    first_name: NotRequired[str | None]
    last_name: NotRequired[str | None]
    status: NotRequired[StatusOrStr | None]
    status_reason: NotRequired[str | None]
    unsubscribed: NotRequired[bool | None]
    attributes: NotRequired[dict[str, Any] | None]
