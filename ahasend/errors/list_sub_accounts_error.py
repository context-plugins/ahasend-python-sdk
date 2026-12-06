from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

ListSubAccountsErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _ListSubAccountsError:
    def map(self, status_code: int, content: bytes) -> ListSubAccountsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 500:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


list_sub_accounts_error_mapper: Final[ErrorMapper[ListSubAccountsErrorBody]] = _ListSubAccountsError()
