from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

RemoveAccountMemberErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _RemoveAccountMemberError:
    def map(self, status_code: int, content: bytes) -> RemoveAccountMemberErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 500:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


remove_account_member_error_mapper: Final[ErrorMapper[RemoveAccountMemberErrorBody]] = _RemoveAccountMemberError()
