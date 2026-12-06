from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

DiscardTemplateDraftErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _DiscardTemplateDraftError:
    def map(self, status_code: int, content: bytes) -> DiscardTemplateDraftErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 429 | 500 | 503:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


discard_template_draft_error_mapper: Final[ErrorMapper[DiscardTemplateDraftErrorBody]] = _DiscardTemplateDraftError()
