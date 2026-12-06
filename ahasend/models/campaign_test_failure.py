from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CampaignTestFailure(SdkBaseModel):
    """An address the mail server refused."""

    email: str
    """The address as the mail server reported it, which can be one the request did not hold."""

    message: str
    """Why the address was refused"""


class CampaignTestFailureDict(TypedDict):
    email: str
    message: str
