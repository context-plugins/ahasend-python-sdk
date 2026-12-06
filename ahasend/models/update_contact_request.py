from __future__ import annotations

from typing import Any

from pydantic import ConfigDict, EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .enums.status import StatusOrStr


class UpdateContactRequest(SdkBaseModel):
    """A partial contact update. Omitted or null scalar fields and a null attributes object leave stored values
    unchanged. A present attributes object is merged; a null member removes that attribute key."""

    model_config = ConfigDict(extra="forbid")

    email: OptionalNullable[EmailStr] = UNSET
    first_name: OptionalNullable[str] = UNSET
    last_name: OptionalNullable[str] = UNSET
    status: OptionalNullable[StatusOrStr] = UNSET
    status_reason: OptionalNullable[str] = UNSET
    unsubscribed: OptionalNullable[bool] = UNSET
    attributes: OptionalNullable[dict[str, Any]] = UNSET


class UpdateContactRequestDict(TypedDict):
    email: NotRequired[EmailStr | None]
    first_name: NotRequired[str | None]
    last_name: NotRequired[str | None]
    status: NotRequired[StatusOrStr | None]
    status_reason: NotRequired[str | None]
    unsubscribed: NotRequired[bool | None]
    attributes: NotRequired[dict[str, Any] | None]
