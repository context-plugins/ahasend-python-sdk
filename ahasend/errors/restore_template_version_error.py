from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

RestoreTemplateVersionErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _RestoreTemplateVersionError:
    def map(self, status_code: int, content: bytes) -> RestoreTemplateVersionErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 409 | 422 | 429 | 500 | 503:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


restore_template_version_error_mapper: Final[
    ErrorMapper[RestoreTemplateVersionErrorBody]
] = _RestoreTemplateVersionError()
