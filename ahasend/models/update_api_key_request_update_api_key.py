from __future__ import annotations

from typing import Any

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateApiKeyRequestUpdateApiKey(SdkBaseModel):
    scopes: list[Any]


class UpdateApiKeyRequestUpdateApiKeyDict(TypedDict):
    scopes: list[Any]
