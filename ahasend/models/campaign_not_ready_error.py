from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .campaign_issue import CampaignIssue, CampaignIssueDict


class CampaignNotReadyError(SdkBaseModel):
    """A refusal. A campaign with issues is refused with ``campaign is not ready to send`` and the issues that block the
    request; every other refusal has only ``message``."""

    message: str
    """Error message"""

    issues: Optional[list[CampaignIssue]] = UNSET
    """The issues that block the request, in the order of ``CampaignIssue``. For a test, every issue but
    ``unsubscribe_link_missing``."""


class CampaignNotReadyErrorDict(TypedDict):
    message: str
    issues: NotRequired[list[CampaignIssueDict]]
