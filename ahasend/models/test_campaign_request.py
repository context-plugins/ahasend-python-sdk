from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TestCampaignRequest(SdkBaseModel):
    """The addresses to send a test to."""

    model_config = ConfigDict(extra="forbid")

    to: list[str]
    """1 to 5 addresses, counted after addresses that differ only in case are dropped. An entry may carry a display
    name, such as ``Ann <ann@example.com>``; the test goes to the address alone."""


class TestCampaignRequestDict(TypedDict):
    to: list[str]
