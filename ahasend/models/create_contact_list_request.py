from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class CreateContactListRequest(SdkBaseModel):
    """The writable list projection. A property that is not writable is rejected with 400 naming it."""

    model_config = ConfigDict(extra="forbid")

    name: str
    """Trimmed before it is measured and stored. The bound counts characters rather than bytes, and a name that is empty
    after trimming is rejected."""

    description: OptionalNullable[str] = UNSET
    """Trimmed before it is measured and stored. The bound counts characters rather than bytes. Null and omission both
    store an empty description."""

    tags: OptionalNullable[list[str]] = UNSET
    """Each tag is trimmed, empty tags are dropped, and duplicates are collapsed; at most 50 tags may survive that
    normalization. A null element is rejected rather than read as an empty string. Null and omission both store an empty
    array."""


class CreateContactListRequestDict(TypedDict):
    name: str
    description: NotRequired[str | None]
    tags: NotRequired[list[str] | None]
