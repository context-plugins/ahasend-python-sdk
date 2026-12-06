from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class RestoreTemplateVersionRequest(SdkBaseModel):
    """Optional. An empty body restores without publishing."""

    model_config = ConfigDict(extra="forbid")

    publish: bool = False
    """Publish the draft once the version is restored into it."""


class RestoreTemplateVersionRequestDict(TypedDict):
    publish: NotRequired[bool]
