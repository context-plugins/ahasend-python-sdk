from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.code import CodeOrStr


class CampaignIssue(SdkBaseModel):
    """A reason the campaign cannot be sent yet."""

    code: CodeOrStr
    """- ``sender_missing``: the campaign has no complete sender, or its domain was deleted.
    - ``lists_missing``: the campaign has no list that still exists.
    - ``subject_missing``: the campaign has no subject.
    - ``preheader_missing``: the campaign has no preview text.
    - ``design_missing``: the campaign has no design, or its design has no HTML.
    - ``text_broken``: the subject, the preview text or the design holds template syntax that cannot be rendered, so
        every message would fail.
    - ``text_unchecked``: the subject, the preview text and the design could not be checked right now. Nothing is wrong
        with them that is known; try again in a moment. Under load it can come and go between reads.
    - ``unsubscribe_link_missing``: the HTML does not use ``{{ unsubscribe_url }}``, with or without filters."""

    message: str
    """What to do, in the words the dashboard uses."""


class CampaignIssueDict(TypedDict):
    code: CodeOrStr
    message: str
