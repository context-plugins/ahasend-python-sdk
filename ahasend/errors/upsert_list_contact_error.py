from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

UpsertListContactErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _UpsertListContactError:
    def map(self, status_code: int, content: bytes) -> UpsertListContactErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 409 | 429 | 500:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


upsert_list_contact_error_mapper: Final[ErrorMapper[UpsertListContactErrorBody]] = _UpsertListContactError()
