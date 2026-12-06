from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .user_account import UserAccount, UserAccountDict


class AccountMembersResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    """Object type identifier"""

    data: list[UserAccount]
    """Array of account members"""


class AccountMembersResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[UserAccountDict]
