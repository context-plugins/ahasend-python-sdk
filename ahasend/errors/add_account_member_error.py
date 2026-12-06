from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

AddAccountMemberErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _AddAccountMemberError:
    def map(self, status_code: int, content: bytes) -> AddAccountMemberErrorBody:
        match status_code:
            case 400 | 401 | 403 | 409 | 422 | 500:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


add_account_member_error_mapper: Final[ErrorMapper[AddAccountMemberErrorBody]] = _AddAccountMemberError()
