from __future__ import annotations

from typing import Any

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateApiKeyRequestUpdateSubAccountApiKey(SdkBaseModel):
    scopes: list[Any]


class UpdateApiKeyRequestUpdateSubAccountApiKeyDict(TypedDict):
    scopes: list[Any]
