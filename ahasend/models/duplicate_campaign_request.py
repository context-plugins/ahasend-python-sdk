from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DuplicateCampaignRequest(SdkBaseModel):
    """The copy's name. Without one the copy is named ``Copy of`` and the source's name, cut to 255 characters."""

    model_config = ConfigDict(extra="forbid")

    name: Optional[str] = UNSET
    """Name of the copy. Spaces around it are dropped."""


class DuplicateCampaignRequestDict(TypedDict):
    name: NotRequired[str]
