from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.sending_type_create_domain_request import SendingTypeCreateDomainRequestOrStr


class CreateDomainRequest(SdkBaseModel):
    domain: str
    """Fully qualified domain name"""

    dkim_private_key: Optional[str] = UNSET
    """DKIM Private Key for the domain. Only RSA keys with a minimum key size of 1024 bits are supported.

    **Note:** This parameter is only supported on `Platform Partner <https://ahasend.com/partners>`__ accounts.

    <Note>Key size of at least 1024 bits is supported; 2048 bit keys are strongly recommended for improved
    security.</Note>"""

    tracking_subdomain: Optional[str] = UNSET
    """Optional custom tracking subdomain. Omit to use the default on create. Applies to both manual-DNS and managed-DNS
    domains."""

    return_path_subdomain: Optional[str] = UNSET
    """Optional custom return-path subdomain. Omit to use the default on create. Applies to both manual-DNS and
    managed-DNS domains."""

    subscription_subdomain: Optional[str] = UNSET
    """Optional custom subscription management subdomain. Omit to use the default on create. Applies to both manual-DNS
    and managed-DNS domains."""

    media_subdomain: Optional[str] = UNSET
    """Optional custom media subdomain. Omit to use the default on create. Applies to both manual-DNS and managed-DNS
    domains."""

    dkim_rotation_interval_days: Optional[int] = UNSET
    """Optional custom DKIM rotation interval in days. Only supported for managed DNS domains on eligible plans."""

    dkim_selector: OptionalNullable[str] = UNSET
    """Optional custom DKIM selector for the domain. Omit, send null, or send an empty or whitespace-only string to use
    the default selector (no per-domain override); the value is trimmed before it is interpreted, so whitespace-only
    input is treated as empty.

    When provided, it is normalized to lowercase and must be a single DNS label: 1-62 characters using lowercase
    letters, numbers, and hyphens only, without a leading or trailing hyphen.

    **Note:** This parameter is only supported on `Platform Partner <https://ahasend.com/partners>`__ accounts."""

    sending_type: Optional[SendingTypeCreateDomainRequestOrStr] = UNSET
    """The type of email that you send from the domain. Omit to create a transactional domain. Null and empty values are
    refused."""


class CreateDomainRequestDict(TypedDict):
    domain: str
    dkim_private_key: NotRequired[str]
    tracking_subdomain: NotRequired[str]
    return_path_subdomain: NotRequired[str]
    subscription_subdomain: NotRequired[str]
    media_subdomain: NotRequired[str]
    dkim_rotation_interval_days: NotRequired[int]
    dkim_selector: NotRequired[str | None]
    sending_type: NotRequired[SendingTypeCreateDomainRequestOrStr]
