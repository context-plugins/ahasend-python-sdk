from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.send_email_error import SendEmailErrorBody, send_email_error_mapper
from ..models.email import Email, EmailDict
from ..models.successful_response import SuccessfulResponse
from ..server.server import Server


class EmailApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EmailApiWithRawResponse(client, server, auth)

    def send_email(
        self, body: Email | EmailDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> SuccessfulResponse:
        """You can send emails to up to 100 recipients using this API at the same time.

        Args:
            body: Email object.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Request was accepted. This doesn't necessarily mean immediate delivery or even queueing of the emails for
            delivery. It just means that the request was well-formed and accepted, but you need to check the response
            for success_count and fail_count to make sure about the status of your request.

        Raises:
            ApiError: The request is malformed and could not be validated. You are not allowed to send for any reason
                such as invalid credentials, not having access to the sending domain, etc. ``error`` is
                ``BadRequestResponse | AccessDeniedResponse | RawError``."""
        return unwrap(self._with_raw_response.send_email(body, request_options=request_options))

    @property
    def with_raw_response(self) -> EmailApiWithRawResponse:
        return self._with_raw_response


class AsyncEmailApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEmailApiWithRawResponse(client, server, auth)

    async def send_email(
        self, body: Email | EmailDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SuccessfulResponse:
        """You can send emails to up to 100 recipients using this API at the same time.

        Args:
            body: Email object.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Request was accepted. This doesn't necessarily mean immediate delivery or even queueing of the emails for
            delivery. It just means that the request was well-formed and accepted, but you need to check the response
            for success_count and fail_count to make sure about the status of your request.

        Raises:
            ApiError: The request is malformed and could not be validated. You are not allowed to send for any reason
                such as invalid credentials, not having access to the sending domain, etc. ``error`` is
                ``BadRequestResponse | AccessDeniedResponse | RawError``."""
        return unwrap(await self._with_raw_response.send_email(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEmailApiWithRawResponse:
        return self._with_raw_response


class EmailApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def send_email(
        self, body: Email | EmailDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessfulResponse, SendEmailErrorBody]:
        """You can send emails to up to 100 recipients using this API at the same time.

        Args:
            body: Email object.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aha_send_email_api("/email/send"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Email | EmailDict](body),
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[SuccessfulResponse],
            error_mapper=send_email_error_mapper,
            request_options=request_options,
        )


class AsyncEmailApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def send_email(
        self, body: Email | EmailDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessfulResponse, SendEmailErrorBody]:
        """You can send emails to up to 100 recipients using this API at the same time.

        Args:
            body: Email object.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aha_send_email_api("/email/send"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Email | EmailDict](body),
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[SuccessfulResponse],
            error_mapper=send_email_error_mapper,
            request_options=request_options,
        )
