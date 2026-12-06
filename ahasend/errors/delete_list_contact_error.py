from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

DeleteListContactErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _DeleteListContactError:
    def map(self, status_code: int, content: bytes) -> DeleteListContactErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 409 | 429 | 500:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


delete_list_contact_error_mapper: Final[ErrorMapper[DeleteListContactErrorBody]] = _DeleteListContactError()
