from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateAccountRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """Account name"""

    website: Optional[str] = UNSET
    """Account website. A domain such as ``acme.com``, or an http(s) URL such as ``https://acme.com``, which is reduced
    to its host before it is stored"""

    about: Optional[str] = UNSET
    """Account description (used for account verification)"""

    track_opens: Optional[bool] = UNSET
    """Default open tracking setting"""

    track_clicks: Optional[bool] = UNSET
    """Default click tracking setting"""

    reject_bad_recipients: Optional[bool] = UNSET
    """Whether to reject bad recipients"""

    reject_mistyped_recipients: Optional[bool] = UNSET
    """Whether to reject mistyped recipients"""

    message_metadata_retention: Optional[int] = UNSET
    """Default message metadata retention in days"""

    message_data_retention: Optional[int] = UNSET
    """Default message data retention in days"""


class UpdateAccountRequestDict(TypedDict):
    name: NotRequired[str]
    website: NotRequired[str]
    about: NotRequired[str]
    track_opens: NotRequired[bool]
    track_clicks: NotRequired[bool]
    reject_bad_recipients: NotRequired[bool]
    reject_mistyped_recipients: NotRequired[bool]
    message_metadata_retention: NotRequired[int]
    message_data_retention: NotRequired[int]
