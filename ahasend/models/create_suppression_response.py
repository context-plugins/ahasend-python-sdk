from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .suppression import Suppression, SuppressionDict


class CreateSuppressionResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    """Object type identifier"""

    data: list[Suppression]
    """Array of suppressions"""


class CreateSuppressionResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[SuppressionDict]
