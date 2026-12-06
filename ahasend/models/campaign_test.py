from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .campaign_test_failure import CampaignTestFailure, CampaignTestFailureDict


class CampaignTest(SdkBaseModel):
    """What a test send did."""

    object_: Literal["campaign_test"] = Field(default="campaign_test", alias="object")
    """Object type identifier"""

    sent_to: list[str]
    """The addresses the mail server accepted"""

    failed: list[CampaignTestFailure]
    """The addresses the mail server refused"""

    result_unknown: bool
    """True when the mail server took the request but its answer could not be read. The test may have gone out;
    ``sent_to`` and ``failed`` are empty. Check the inboxes before you send another."""


class CampaignTestDict(TypedDict):
    object_: Literal["campaign_test"]
    sent_to: list[str]
    failed: list[CampaignTestFailureDict]
    result_unknown: bool
