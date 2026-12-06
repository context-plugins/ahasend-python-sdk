from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.campaign_not_ready import CampaignNotReady
from ..models.error_response import ErrorResponse

SendCampaignErrorBody: TypeAlias = CampaignNotReady | ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _SendCampaignError:
    def map(self, status_code: int, content: bytes) -> SendCampaignErrorBody:
        match status_code:
            case 400:
                return decode_json[CampaignNotReady](content)
            case 401 | 403 | 404 | 409 | 422 | 429 | 500:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


send_campaign_error_mapper: Final[ErrorMapper[SendCampaignErrorBody]] = _SendCampaignError()
