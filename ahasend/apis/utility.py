from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    unwrap,
)
from ..errors.ping_error import PingErrorBody, ping_error_mapper
from ..models.success_response import SuccessResponse
from ..server.server import Server


class Utility:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UtilityWithRawResponse(client, server, auth)

    def ping(self, *, request_options: RequestOptionsOrDict | None = None) -> SuccessResponse:
        """Health check endpoint that returns a simple pong response

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Pong response

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(self._with_raw_response.ping(request_options=request_options))

    @property
    def with_raw_response(self) -> UtilityWithRawResponse:
        return self._with_raw_response


class AsyncUtility:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUtilityWithRawResponse(client, server, auth)

    async def ping(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> SuccessResponse:
        """Health check endpoint that returns a simple pong response

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Pong response

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(await self._with_raw_response.ping(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncUtilityWithRawResponse:
        return self._with_raw_response


class UtilityWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def ping(self, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessResponse, PingErrorBody]:
        """Health check endpoint that returns a simple pong response

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/ping"),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SuccessResponse],
            error_mapper=ping_error_mapper,
            request_options=request_options,
        )


class AsyncUtilityWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def ping(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, PingErrorBody]:
        """Health check endpoint that returns a simple pong response

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/ping"),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SuccessResponse],
            error_mapper=ping_error_mapper,
            request_options=request_options,
        )
