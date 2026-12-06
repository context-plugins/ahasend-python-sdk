from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    AnySchemes,
    ApiResult,
    AsyncAnySchemes,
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
from ..errors.create_smtp_credential_error import CreateSmtpCredentialErrorBody, create_smtp_credential_error_mapper
from ..errors.delete_smtp_credential_error import DeleteSmtpCredentialErrorBody, delete_smtp_credential_error_mapper
from ..errors.get_smtp_credential_error import GetSmtpCredentialErrorBody, get_smtp_credential_error_mapper
from ..errors.get_smtp_credentials_error import GetSmtpCredentialsErrorBody, get_smtp_credentials_error_mapper
from ..models.create_smtp_credential_request import CreateSmtpCredentialRequest, CreateSmtpCredentialRequestDict
from ..models.created_smtp_credential import CreatedSmtpCredential
from ..models.paginated_smtp_credentials_response import PaginatedSmtpCredentialsResponse
from ..models.smtp_credential import SmtpCredential
from ..models.success_response import SuccessResponse
from ..server.server import Server


class SmtpCredentials:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SmtpCredentialsWithRawResponse(client, server, auth)

    def create_smtp_credential(
        self,
        account_id: UUID,
        body: CreateSmtpCredentialRequest | CreateSmtpCredentialRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatedSmtpCredential:
        """Creates a new SMTP credential for SMTP authentication. A ``scoped`` credential requires at least one domain
        and the key must have write permission for every supplied domain. A ``global`` credential requires
        ``smtp-credentials:write:all``; supplied domains are accepted but ignored, and the response contains ``domains:
        []``. SMTP credentials have no update endpoint.

        Args:
            account_id: Account ID
            body: The request body.
            idempotency_key: Optional idempotency key for safe request retries. Must be a unique string for each logical
                request. An identical request with a completed stored outcome returns the original status and body. An
                in-progress execution returns 409, a changed method/path/body returns 422, and a released 5xx execution
                may run again. Keys for non-secret responses expire after 24 hours. API-key create responses include a
                one-time ``secret_key``, so successful encrypted replay responses for those operations expire after 5
                minutes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            SMTP credential created successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Request in progress. This response always includes
                ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use that header
                tuple, not the human-readable message, to distinguish this retryable idempotency state from other HTTP
                409s. Idempotency key was already used with a different HTTP method, resolved request path, or request
                body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Internal server error
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.create_smtp_credential(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def delete_smtp_credential(
        self, account_id: UUID, smtp_credential_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Deletes an SMTP credential. Access requires the global delete role or a delete role matching at least one
        associated domain.

        Args:
            account_id: Account ID
            smtp_credential_id: SMTP Credential ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            SMTP credential deleted successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden SMTP credential not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.delete_smtp_credential(
                account_id, smtp_credential_id, request_options=request_options
            ),
        )

    def get_smtp_credential(
        self, account_id: UUID, smtp_credential_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> SmtpCredential:
        """Returns a specific SMTP credential by ID. Access requires the global read role or a read role matching at
        least one associated domain.

        Args:
            account_id: Account ID
            smtp_credential_id: SMTP Credential ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            SMTP credential details

        Raises:
            ApiError: Bad request Unauthorized Forbidden SMTP credential not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_smtp_credential(account_id, smtp_credential_id, request_options=request_options)
        )

    def get_smtp_credentials(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PaginatedSmtpCredentialsResponse:
        """Returns a list of SMTP credentials for the account. The global read role sees all credentials; domain-scoped
        roles return credentials associated with at least one authorized domain.

        Args:
            account_id: Account ID
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of SMTP credentials

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_smtp_credentials(
                account_id, limit=limit, after=after, before=before, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> SmtpCredentialsWithRawResponse:
        return self._with_raw_response


class AsyncSmtpCredentials:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSmtpCredentialsWithRawResponse(client, server, auth)

    async def create_smtp_credential(
        self,
        account_id: UUID,
        body: CreateSmtpCredentialRequest | CreateSmtpCredentialRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatedSmtpCredential:
        """Creates a new SMTP credential for SMTP authentication. A ``scoped`` credential requires at least one domain
        and the key must have write permission for every supplied domain. A ``global`` credential requires
        ``smtp-credentials:write:all``; supplied domains are accepted but ignored, and the response contains ``domains:
        []``. SMTP credentials have no update endpoint.

        Args:
            account_id: Account ID
            body: The request body.
            idempotency_key: Optional idempotency key for safe request retries. Must be a unique string for each logical
                request. An identical request with a completed stored outcome returns the original status and body. An
                in-progress execution returns 409, a changed method/path/body returns 422, and a released 5xx execution
                may run again. Keys for non-secret responses expire after 24 hours. API-key create responses include a
                one-time ``secret_key``, so successful encrypted replay responses for those operations expire after 5
                minutes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            SMTP credential created successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Request in progress. This response always includes
                ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use that header
                tuple, not the human-readable message, to distinguish this retryable idempotency state from other HTTP
                409s. Idempotency key was already used with a different HTTP method, resolved request path, or request
                body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Internal server error
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.create_smtp_credential(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def delete_smtp_credential(
        self, account_id: UUID, smtp_credential_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Deletes an SMTP credential. Access requires the global delete role or a delete role matching at least one
        associated domain.

        Args:
            account_id: Account ID
            smtp_credential_id: SMTP Credential ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            SMTP credential deleted successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden SMTP credential not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_smtp_credential(
                account_id, smtp_credential_id, request_options=request_options
            ),
        )

    async def get_smtp_credential(
        self, account_id: UUID, smtp_credential_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SmtpCredential:
        """Returns a specific SMTP credential by ID. Access requires the global read role or a read role matching at
        least one associated domain.

        Args:
            account_id: Account ID
            smtp_credential_id: SMTP Credential ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            SMTP credential details

        Raises:
            ApiError: Bad request Unauthorized Forbidden SMTP credential not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_smtp_credential(
                account_id, smtp_credential_id, request_options=request_options
            ),
        )

    async def get_smtp_credentials(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PaginatedSmtpCredentialsResponse:
        """Returns a list of SMTP credentials for the account. The global read role sees all credentials; domain-scoped
        roles return credentials associated with at least one authorized domain.

        Args:
            account_id: Account ID
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of SMTP credentials

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_smtp_credentials(
                account_id, limit=limit, after=after, before=before, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSmtpCredentialsWithRawResponse:
        return self._with_raw_response


class SmtpCredentialsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_smtp_credential(
        self,
        account_id: UUID,
        body: CreateSmtpCredentialRequest | CreateSmtpCredentialRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatedSmtpCredential, CreateSmtpCredentialErrorBody]:
        """Creates a new SMTP credential for SMTP authentication. A ``scoped`` credential requires at least one domain
        and the key must have write permission for every supplied domain. A ``global`` credential requires
        ``smtp-credentials:write:all``; supplied domains are accepted but ignored, and the response contains ``domains:
        []``. SMTP credentials have no update endpoint.

        Args:
            account_id: Account ID
            body: The request body.
            idempotency_key: Optional idempotency key for safe request retries. Must be a unique string for each logical
                request. An identical request with a completed stored outcome returns the original status and body. An
                in-progress execution returns 409, a changed method/path/body returns 422, and a released 5xx execution
                may run again. Keys for non-secret responses expire after 24 hours. API-key create responses include a
                one-time ``secret_key``, so successful encrypted replay responses for those operations expire after 5
                minutes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/accounts/{account_id}/smtp-credentials"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateSmtpCredentialRequest | CreateSmtpCredentialRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[CreatedSmtpCredential],
            error_mapper=create_smtp_credential_error_mapper,
            request_options=request_options,
        )

    def delete_smtp_credential(
        self, account_id: UUID, smtp_credential_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteSmtpCredentialErrorBody]:
        """Deletes an SMTP credential. Access requires the global delete role or a delete role matching at least one
        associated domain.

        Args:
            account_id: Account ID
            smtp_credential_id: SMTP Credential ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/smtp-credentials/{smtp_credential_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("smtp_credential_id", smtp_credential_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[SuccessResponse],
            error_mapper=delete_smtp_credential_error_mapper,
            request_options=request_options,
        )

    def get_smtp_credential(
        self, account_id: UUID, smtp_credential_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SmtpCredential, GetSmtpCredentialErrorBody]:
        """Returns a specific SMTP credential by ID. Access requires the global read role or a read role matching at
        least one associated domain.

        Args:
            account_id: Account ID
            smtp_credential_id: SMTP Credential ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/smtp-credentials/{smtp_credential_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("smtp_credential_id", smtp_credential_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[SmtpCredential],
            error_mapper=get_smtp_credential_error_mapper,
            request_options=request_options,
        )

    def get_smtp_credentials(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedSmtpCredentialsResponse, GetSmtpCredentialsErrorBody]:
        """Returns a list of SMTP credentials for the account. The global read role sees all credentials; domain-scoped
        roles return credentials associated with at least one authorized domain.

        Args:
            account_id: Account ID
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/smtp-credentials"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[PaginatedSmtpCredentialsResponse],
            error_mapper=get_smtp_credentials_error_mapper,
            request_options=request_options,
        )


class AsyncSmtpCredentialsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_smtp_credential(
        self,
        account_id: UUID,
        body: CreateSmtpCredentialRequest | CreateSmtpCredentialRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatedSmtpCredential, CreateSmtpCredentialErrorBody]:
        """Creates a new SMTP credential for SMTP authentication. A ``scoped`` credential requires at least one domain
        and the key must have write permission for every supplied domain. A ``global`` credential requires
        ``smtp-credentials:write:all``; supplied domains are accepted but ignored, and the response contains ``domains:
        []``. SMTP credentials have no update endpoint.

        Args:
            account_id: Account ID
            body: The request body.
            idempotency_key: Optional idempotency key for safe request retries. Must be a unique string for each logical
                request. An identical request with a completed stored outcome returns the original status and body. An
                in-progress execution returns 409, a changed method/path/body returns 422, and a released 5xx execution
                may run again. Keys for non-secret responses expire after 24 hours. API-key create responses include a
                one-time ``secret_key``, so successful encrypted replay responses for those operations expire after 5
                minutes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/accounts/{account_id}/smtp-credentials"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateSmtpCredentialRequest | CreateSmtpCredentialRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[CreatedSmtpCredential],
            error_mapper=create_smtp_credential_error_mapper,
            request_options=request_options,
        )

    async def delete_smtp_credential(
        self, account_id: UUID, smtp_credential_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteSmtpCredentialErrorBody]:
        """Deletes an SMTP credential. Access requires the global delete role or a delete role matching at least one
        associated domain.

        Args:
            account_id: Account ID
            smtp_credential_id: SMTP Credential ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/smtp-credentials/{smtp_credential_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("smtp_credential_id", smtp_credential_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[SuccessResponse],
            error_mapper=delete_smtp_credential_error_mapper,
            request_options=request_options,
        )

    async def get_smtp_credential(
        self, account_id: UUID, smtp_credential_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SmtpCredential, GetSmtpCredentialErrorBody]:
        """Returns a specific SMTP credential by ID. Access requires the global read role or a read role matching at
        least one associated domain.

        Args:
            account_id: Account ID
            smtp_credential_id: SMTP Credential ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/smtp-credentials/{smtp_credential_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("smtp_credential_id", smtp_credential_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[SmtpCredential],
            error_mapper=get_smtp_credential_error_mapper,
            request_options=request_options,
        )

    async def get_smtp_credentials(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedSmtpCredentialsResponse, GetSmtpCredentialsErrorBody]:
        """Returns a list of SMTP credentials for the account. The global read role sees all credentials; domain-scoped
        roles return credentials associated with at least one authorized domain.

        Args:
            account_id: Account ID
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/smtp-credentials"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[PaginatedSmtpCredentialsResponse],
            error_mapper=get_smtp_credentials_error_mapper,
            request_options=request_options,
        )
