from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .campaign_stats_rates import CampaignStatsRates, CampaignStatsRatesDict
from .campaign_stats_report import CampaignStatsReport, CampaignStatsReportDict


class CampaignStats(SdkBaseModel):
    """The numbers of a campaign. The counters are live; ``report`` is the stored report, which is recounted from time
    to time. A request never counts: when the report is missing or old, it asks for a recount and answers what is
    stored, so read again later for the new numbers."""

    object_: Literal["campaign_stats"] = Field(default="campaign_stats", alias="object")
    """Object type identifier"""

    campaign_id: UUID
    """Campaign ID"""

    recipients: int
    """Recipients the campaign sends to"""

    delivered: int
    """Messages delivered"""

    opens: int
    """Opens, without bots"""

    clicks: int
    """Clicks, without bots"""

    unsubscribes: int
    """Recipients who unsubscribed"""

    complaints: int
    """Recipients who marked the message as spam"""

    report: CampaignStatsReport | None
    """The stored report. Null until the campaign's first recount."""

    rates: CampaignStatsRates
    """Percentages from 0 to 100 with two decimals. Each is null while ``report`` is null or its base is zero."""

    recount_failed: bool
    """True while the last recount of the report failed, so ``report`` may be old."""


class CampaignStatsDict(TypedDict):
    object_: Literal["campaign_stats"]
    campaign_id: UUID
    recipients: int
    delivered: int
    opens: int
    clicks: int
    unsubscribes: int
    complaints: int
    report: CampaignStatsReportDict | None
    rates: CampaignStatsRatesDict
    recount_failed: bool
