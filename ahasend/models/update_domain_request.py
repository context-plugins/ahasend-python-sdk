from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.sending_type import SendingTypeOrStr


class UpdateDomainRequest(SdkBaseModel):
    tracking_subdomain: Optional[str] = UNSET
    """Optional custom tracking subdomain. Omit to leave the current value unchanged. Applies to both manual-DNS and
    managed-DNS domains."""

    return_path_subdomain: Optional[str] = UNSET
    """Optional custom return-path subdomain. Omit to leave the current value unchanged. Applies to both manual-DNS and
    managed-DNS domains."""

    subscription_subdomain: Optional[str] = UNSET
    """Optional custom subscription management subdomain. Omit to leave the current value unchanged. Applies to both
    manual-DNS and managed-DNS domains."""

    media_subdomain: Optional[str] = UNSET
    """Optional custom media subdomain. Omit to leave the current value unchanged. Applies to both manual-DNS and
    managed-DNS domains."""

    dkim_rotation_interval_days: Optional[int] = UNSET
    """Optional custom DKIM rotation interval in days. Omit to leave the current value unchanged. Only supported for
    managed DNS domains on eligible plans."""

    dkim_selector: OptionalNullable[str] = UNSET
    """Optional custom DKIM selector for the domain. Omit or send null to leave the current value unchanged; send an
    empty or whitespace-only string to clear the override and revert to the default selector. The value is trimmed
    before it is interpreted, so whitespace-only input clears the override just like an empty string.

    When provided, it is normalized to lowercase and must be a single DNS label: 1-62 characters using lowercase
    letters, numbers, and hyphens only, without a leading or trailing hyphen. It cannot be changed once the selector
    locks after DNS verification or while a DKIM key rotation is in progress.

    **Note:** This parameter is only supported on `Platform Partner <https://ahasend.com/partners>`__ accounts."""

    sending_type: Optional[SendingTypeOrStr] = UNSET
    """The type of email that you send from the domain. Omit to leave the current value unchanged. Null and empty values
    are refused. A change applies to new messages in a maximum of five minutes."""


class UpdateDomainRequestDict(TypedDict):
    tracking_subdomain: NotRequired[str]
    return_path_subdomain: NotRequired[str]
    subscription_subdomain: NotRequired[str]
    media_subdomain: NotRequired[str]
    dkim_rotation_interval_days: NotRequired[int]
    dkim_selector: NotRequired[str | None]
    sending_type: NotRequired[SendingTypeOrStr]
