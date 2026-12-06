from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CampaignStatsRates(SdkBaseModel):
    """Percentages from 0 to 100 with two decimals. Each is null while ``report`` is null or its base is zero."""

    open_rate: float | None
    """Openers out of ``delivered``, at most 100"""

    click_rate: float | None
    """Clickers out of ``delivered``, at most 100"""

    bounce_rate: float | None
    """Bounces out of ``report.recipients``"""

    deferral_rate: float | None
    """Deferrals out of ``report.recipients``"""


class CampaignStatsRatesDict(TypedDict):
    open_rate: float | None
    click_rate: float | None
    bounce_rate: float | None
    deferral_rate: float | None
