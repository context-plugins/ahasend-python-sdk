from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..update_api_key_request import UpdateApiKeyRequest, UpdateApiKeyRequestDict
from ..update_api_key_request_update_api_key import UpdateApiKeyRequestUpdateApiKey, UpdateApiKeyRequestUpdateApiKeyDict
from ..update_api_key_request_update_api_key_with_ip_allow_list import (
    UpdateApiKeyRequestUpdateApiKeyWithIpAllowList,
    UpdateApiKeyRequestUpdateApiKeyWithIpAllowListDict,
)

UpdateApiKeyRequestUpdateApiKeyAnyOf: TypeAlias = Annotated[
    UpdateApiKeyRequest | UpdateApiKeyRequestUpdateApiKey | UpdateApiKeyRequestUpdateApiKeyWithIpAllowList | Unknown,
    Field(union_mode="left_to_right"),
]
"""At least one non-null field must be provided, and at least one provided value must differ from the current value.
Omitted or null fields are left unchanged."""

UpdateApiKeyRequestUpdateApiKeyAnyOfDict: TypeAlias = (
    UpdateApiKeyRequestDict | UpdateApiKeyRequestUpdateApiKeyDict | UpdateApiKeyRequestUpdateApiKeyWithIpAllowListDict
)
