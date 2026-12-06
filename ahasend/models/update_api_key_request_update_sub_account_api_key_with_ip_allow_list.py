from __future__ import annotations

from typing import Any

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateApiKeyRequestUpdateSubAccountApiKeyWithIpAllowList(SdkBaseModel):
    ip_allow_list: list[Any]


class UpdateApiKeyRequestUpdateSubAccountApiKeyWithIpAllowListDict(TypedDict):
    ip_allow_list: list[Any]
