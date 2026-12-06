from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

CreateMessageErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _CreateMessageError:
    def map(self, status_code: int, content: bytes) -> CreateMessageErrorBody:
        match status_code:
            case 400 | 401 | 403 | 409 | 422 | 500 | 503:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


create_message_error_mapper: Final[ErrorMapper[CreateMessageErrorBody]] = _CreateMessageError()
