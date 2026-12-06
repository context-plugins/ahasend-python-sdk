from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class UpdateContactListRequest(SdkBaseModel):
    """A partial list update. An omitted or null property leaves the stored value unchanged; a present ``tags`` array
    replaces the stored tags, and an empty one clears them. A property that is not writable is rejected with 400 naming
    it."""

    model_config = ConfigDict(extra="forbid")

    name: OptionalNullable[str] = UNSET
    """Trimmed before it is measured and stored, exactly as on create. The bound counts characters rather than bytes,
    and a name that is empty after trimming is rejected."""

    description: OptionalNullable[str] = UNSET
    """Trimmed and bounded exactly as on create."""

    tags: OptionalNullable[list[str]] = UNSET
    """Normalized and bounded exactly as on create."""


class UpdateContactListRequestDict(TypedDict):
    name: NotRequired[str | None]
    description: NotRequired[str | None]
    tags: NotRequired[list[str] | None]
