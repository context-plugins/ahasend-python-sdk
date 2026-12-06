from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class CampaignStatsReport(SdkBaseModel):
    """The campaign's stored report, which is recounted from its recipients from time to time."""

    computed_at: RFC3339DateTime
    """When the report was counted"""

    recipients: int
    """The recipients the report counted, the base of ``bounce_rate`` and ``deferral_rate``"""

    openers: int
    """Contacts who opened, each once, without bots"""

    clickers: int
    """Contacts who clicked, each once, without bots"""

    bounces: int
    """Recipients that bounced or failed"""

    deferrals: int
    """Recipients whose delivery was deferred"""

    by_status: dict[str, int]
    """Recipients by status, under the names the dashboard's report shows, such as ``Queued``, ``Delivered``,
    ``Bounced`` or ``Administratively Bounced``. Each name is a ``status`` of List Campaign Recipients."""

    by_bounce_classification: dict[str, int]
    """Bounces by bounce classification. ``Unknown`` counts the bounces with no classification and has no recipient
    page; every other key is a ``bounce_classification`` of List Campaign Recipients."""


class CampaignStatsReportDict(TypedDict):
    computed_at: RFC3339DateTime
    recipients: int
    openers: int
    clickers: int
    bounces: int
    deferrals: int
    by_status: dict[str, int]
    by_bounce_classification: dict[str, int]
