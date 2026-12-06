from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .create_single_message_response import CreateSingleMessageResponse, CreateSingleMessageResponseDict


class CreateMessageResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    """Object type identifier"""

    data: list[CreateSingleMessageResponse]
    """List of messages and their statuses"""


class CreateMessageResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[CreateSingleMessageResponseDict]
