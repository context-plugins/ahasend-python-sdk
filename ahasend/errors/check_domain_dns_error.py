from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

CheckDomainDnsErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _CheckDomainDnsError:
    def map(self, status_code: int, content: bytes) -> CheckDomainDnsErrorBody:
        match status_code:
            case 401 | 403 | 404 | 500 | 503:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


check_domain_dns_error_mapper: Final[ErrorMapper[CheckDomainDnsErrorBody]] = _CheckDomainDnsError()
