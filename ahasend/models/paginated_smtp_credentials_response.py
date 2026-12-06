from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .pagination_info import PaginationInfo, PaginationInfoDict
from .smtp_credential import SmtpCredential, SmtpCredentialDict


class PaginatedSmtpCredentialsResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    """Object type identifier"""

    data: list[SmtpCredential]
    """Array of SMTP credentials"""

    pagination: PaginationInfo


class PaginatedSmtpCredentialsResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[SmtpCredentialDict]
    pagination: PaginationInfoDict
