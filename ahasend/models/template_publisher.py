from __future__ import annotations

from uuid import UUID

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type import TypeOrStr


class TemplatePublisher(SdkBaseModel):
    """Who published a version."""

    type_: TypeOrStr = Field(alias="type")
    """``user`` for a version published in the dashboard, ``api_key`` for one published through the API"""

    id: UUID
    """The user's ID, as Get Account Members shows it, also for a user removed from the account since; or the API key's
    ID."""


class TemplatePublisherDict(TypedDict):
    type_: TypeOrStr
    id: UUID
