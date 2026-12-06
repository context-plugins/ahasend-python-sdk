from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class Account(SdkBaseModel):
    object_: Literal["account"] = Field(default="account", alias="object")
    """Object type identifier"""

    id: UUID
    """Unique identifier for the account"""

    parent_account_id: UUID | None
    """Parent account ID when this account is a sub account"""

    created_at: RFC3339DateTime
    """When the account was created"""

    updated_at: RFC3339DateTime
    """When the account was last updated"""

    name: str
    """Account name"""

    website: str
    """Account website, stored as a bare domain such as ``acme.com``"""

    about: str
    """Account description"""

    track_opens: bool
    """Default open tracking setting"""

    track_clicks: bool
    """Default click tracking setting"""

    reject_bad_recipients: bool
    """Whether to reject bad recipients"""

    reject_mistyped_recipients: bool
    """Whether to reject mistyped recipients"""

    message_metadata_retention: int
    """Default message metadata retention in days"""

    message_data_retention: int
    """Default message data retention in days"""

    owner_id: UUID
    """Account owner user ID"""


class AccountDict(TypedDict):
    object_: Literal["account"]
    id: UUID
    parent_account_id: UUID | None
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    name: str
    website: str
    about: str
    track_opens: bool
    track_clicks: bool
    reject_bad_recipients: bool
    reject_mistyped_recipients: bool
    message_metadata_retention: int
    message_data_retention: int
    owner_id: UUID
