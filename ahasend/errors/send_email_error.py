from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_response import AccessDeniedResponse
from ..models.bad_request_response import BadRequestResponse

SendEmailErrorBody: TypeAlias = BadRequestResponse | AccessDeniedResponse | RawError


@dataclass(frozen=True, slots=True)
class _SendEmailError:
    def map(self, status_code: int, content: bytes) -> SendEmailErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestResponse](content)
            case 403:
                return decode_json[AccessDeniedResponse](content)
            case _:
                return RawError(status_code, content)


send_email_error_mapper: Final[ErrorMapper[SendEmailErrorBody]] = _SendEmailError()
