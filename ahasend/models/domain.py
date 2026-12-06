from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .dns_record import DnsRecord, DnsRecordDict
from .enums.sending_type_domain import SendingTypeDomainOrStr


class Domain(SdkBaseModel):
    object_: Literal["domain"] = Field(default="domain", alias="object")
    """Object type identifier"""

    id: UUID
    """Unique identifier for the domain"""

    created_at: RFC3339DateTime
    """When the domain was created"""

    updated_at: RFC3339DateTime
    """When the domain was last updated"""

    domain: str
    """The domain name"""

    account_id: UUID
    """Account ID this domain belongs to"""

    dns_records: list[DnsRecord]
    """DNS records required for domain verification"""

    last_dns_check_at: RFC3339DateTime | None
    """When DNS records were last checked"""

    dns_valid: bool
    """Whether all required DNS records are properly configured"""

    tracking_subdomain: str | None
    """Custom tracking subdomain. Null means the account or product default is used. Applies to both manual-DNS and
    managed-DNS domains."""

    return_path_subdomain: str | None
    """Custom return-path subdomain. Null means the account or product default is used. Applies to both manual-DNS and
    managed-DNS domains."""

    subscription_subdomain: str | None
    """Custom subscription management subdomain. Null means the account or product default is used. Applies to both
    manual-DNS and managed-DNS domains."""

    media_subdomain: str | None
    """Custom media subdomain. Null means the account or product default is used. Applies to both manual-DNS and
    managed-DNS domains."""

    dkim_rotation_interval_days: int | None
    """Custom DKIM rotation interval in days. Null means the account default is used. Only supported for managed DNS
    domains."""

    dkim_selector: str | None
    """Per-domain DKIM selector override. Null means no per-domain override is set.

    This reports the configured per-domain override only, not the effective selector used for DKIM signing. The
    effective selector is resolved separately and can differ — for example, a selector locked after DNS verification
    takes precedence over this override."""

    rotation_ready: bool
    """Whether the standby DKIM slot is ready for rotation."""

    dsn_recipient: str | None
    """Optional recipient address for delivery status notifications."""

    sending_type: SendingTypeDomainOrStr
    """The type of email that you send from the domain. The sending type affects your deliverability. Marketing email
    from a transactional domain can get your account paused."""

    paused: bool
    """Whether sending from the domain is paused. While the domain is paused, new email from it is refused, and you
    cannot delete or rename it. Your other domains continue to send."""

    paused_at: RFC3339DateTime | None
    """When sending from the domain was paused. Null when the domain is not paused."""

    pause_reason: str | None
    """The reason of the pause. Null when the domain is not paused.

    - ``bounce_rate``: too many recent emails from the domain bounced."""


class DomainDict(TypedDict):
    object_: Literal["domain"]
    id: UUID
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    domain: str
    account_id: UUID
    dns_records: list[DnsRecordDict]
    last_dns_check_at: RFC3339DateTime | None
    dns_valid: bool
    tracking_subdomain: str | None
    return_path_subdomain: str | None
    subscription_subdomain: str | None
    media_subdomain: str | None
    dkim_rotation_interval_days: int | None
    dkim_selector: str | None
    rotation_ready: bool
    dsn_recipient: str | None
    sending_type: SendingTypeDomainOrStr
    paused: bool
    paused_at: RFC3339DateTime | None
    pause_reason: str | None
