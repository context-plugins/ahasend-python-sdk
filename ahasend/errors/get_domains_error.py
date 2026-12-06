from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetDomainsErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetDomainsError:
    def map(self, status_code: int, content: bytes) -> GetDomainsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 500:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_domains_error_mapper: Final[ErrorMapper[GetDomainsErrorBody]] = _GetDomainsError()
