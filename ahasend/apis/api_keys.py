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
from ..errors.create_api_key_error import CreateApiKeyErrorBody, create_api_key_error_mapper
from ..errors.delete_api_key_error import DeleteApiKeyErrorBody, delete_api_key_error_mapper
from ..errors.get_api_key_error import GetApiKeyErrorBody, get_api_key_error_mapper
from ..errors.get_api_keys_error import GetApiKeysErrorBody, get_api_keys_error_mapper
from ..errors.update_api_key_error import UpdateApiKeyErrorBody, update_api_key_error_mapper
from ..models.api_key import ApiKey
from ..models.create_api_key_request import CreateApiKeyRequest, CreateApiKeyRequestDict
from ..models.paginated_api_keys_response import PaginatedApiKeysResponse
from ..models.success_response import SuccessResponse
from ..models.unions.update_api_key_request_update_api_key_any_of import (
    UpdateApiKeyRequestUpdateApiKeyAnyOf,
    UpdateApiKeyRequestUpdateApiKeyAnyOfDict,
)
from ..models.v2_accounts_api_keys_response import V2AccountsApiKeysResponse
from ..server.server import Server


class ApiKeys:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApiKeysWithRawResponse(client, server, auth)

    def create_api_key(
        self,
        account_id: UUID,
        body: CreateApiKeyRequest | CreateApiKeyRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V2AccountsApiKeysResponse:
        """Creates a new API key with the specified scopes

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
            API key created successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Request in progress. This response always includes
                ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use that header
                tuple, not the human-readable message, to distinguish this retryable idempotency state from other HTTP
                409s. Idempotency key was already used with a different HTTP method, resolved request path, or request
                body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Internal server error
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.create_api_key(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def delete_api_key(
        self, account_id: UUID, key_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Deletes an API key

        Args:
            account_id: Account ID
            key_id: API Key ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            API key deleted successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden API key not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.delete_api_key(account_id, key_id, request_options=request_options))

    def get_api_key(
        self, account_id: UUID, key_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiKey:
        """Returns a specific API key by ID

        Args:
            account_id: Account ID
            key_id: API Key ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            API key details

        Raises:
            ApiError: Bad request Unauthorized Forbidden API key not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_api_key(account_id, key_id, request_options=request_options))

    def get_api_keys(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PaginatedApiKeysResponse:
        """Returns a list of API keys for the account

        Args:
            account_id: Account ID
            limit: Maximum number of items to return
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of API keys

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_api_keys(
                account_id, limit=limit, after=after, before=before, request_options=request_options
            ),
        )

    def update_api_key(
        self,
        account_id: UUID,
        key_id: UUID,
        body: UpdateApiKeyRequestUpdateApiKeyAnyOf | UpdateApiKeyRequestUpdateApiKeyAnyOfDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiKey:
        """Updates an existing API key's label and scopes

        Args:
            account_id: Account ID
            key_id: API Key ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            API key updated successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden API key not found Conflict — the request would lock the calling
                API key out of its own account. Returned only when a key updates itself with an ``ip_allow_list`` that
                does not cover the caller's current source IP. No change is persisted. This is a terminal message-only
                conflict; it has no server error code or idempotency headers. Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.update_api_key(account_id, key_id, body, request_options=request_options))

    @property
    def with_raw_response(self) -> ApiKeysWithRawResponse:
        return self._with_raw_response


class AsyncApiKeys:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApiKeysWithRawResponse(client, server, auth)

    async def create_api_key(
        self,
        account_id: UUID,
        body: CreateApiKeyRequest | CreateApiKeyRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V2AccountsApiKeysResponse:
        """Creates a new API key with the specified scopes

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
            API key created successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Request in progress. This response always includes
                ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use that header
                tuple, not the human-readable message, to distinguish this retryable idempotency state from other HTTP
                409s. Idempotency key was already used with a different HTTP method, resolved request path, or request
                body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Internal server error
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.create_api_key(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def delete_api_key(
        self, account_id: UUID, key_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Deletes an API key

        Args:
            account_id: Account ID
            key_id: API Key ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            API key deleted successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden API key not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.delete_api_key(account_id, key_id, request_options=request_options))

    async def get_api_key(
        self, account_id: UUID, key_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiKey:
        """Returns a specific API key by ID

        Args:
            account_id: Account ID
            key_id: API Key ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            API key details

        Raises:
            ApiError: Bad request Unauthorized Forbidden API key not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.get_api_key(account_id, key_id, request_options=request_options))

    async def get_api_keys(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PaginatedApiKeysResponse:
        """Returns a list of API keys for the account

        Args:
            account_id: Account ID
            limit: Maximum number of items to return
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of API keys

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_api_keys(
                account_id, limit=limit, after=after, before=before, request_options=request_options
            ),
        )

    async def update_api_key(
        self,
        account_id: UUID,
        key_id: UUID,
        body: UpdateApiKeyRequestUpdateApiKeyAnyOf | UpdateApiKeyRequestUpdateApiKeyAnyOfDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiKey:
        """Updates an existing API key's label and scopes

        Args:
            account_id: Account ID
            key_id: API Key ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            API key updated successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden API key not found Conflict — the request would lock the calling
                API key out of its own account. Returned only when a key updates itself with an ``ip_allow_list`` that
                does not cover the caller's current source IP. No change is persisted. This is a terminal message-only
                conflict; it has no server error code or idempotency headers. Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.update_api_key(account_id, key_id, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncApiKeysWithRawResponse:
        return self._with_raw_response


class ApiKeysWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_api_key(
        self,
        account_id: UUID,
        body: CreateApiKeyRequest | CreateApiKeyRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V2AccountsApiKeysResponse, CreateApiKeyErrorBody]:
        """Creates a new API key with the specified scopes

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
            url_template=self._server.default("/v2/accounts/{account_id}/api-keys"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateApiKeyRequest | CreateApiKeyRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[V2AccountsApiKeysResponse],
            error_mapper=create_api_key_error_mapper,
            request_options=request_options,
        )

    def delete_api_key(
        self, account_id: UUID, key_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteApiKeyErrorBody]:
        """Deletes an API key

        Args:
            account_id: Account ID
            key_id: API Key ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/api-keys/{key_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("key_id", key_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SuccessResponse],
            error_mapper=delete_api_key_error_mapper,
            request_options=request_options,
        )

    def get_api_key(
        self, account_id: UUID, key_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiKey, GetApiKeyErrorBody]:
        """Returns a specific API key by ID

        Args:
            account_id: Account ID
            key_id: API Key ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/api-keys/{key_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("key_id", key_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[ApiKey],
            error_mapper=get_api_key_error_mapper,
            request_options=request_options,
        )

    def get_api_keys(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedApiKeysResponse, GetApiKeysErrorBody]:
        """Returns a list of API keys for the account

        Args:
            account_id: Account ID
            limit: Maximum number of items to return
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/api-keys"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[PaginatedApiKeysResponse],
            error_mapper=get_api_keys_error_mapper,
            request_options=request_options,
        )

    def update_api_key(
        self,
        account_id: UUID,
        key_id: UUID,
        body: UpdateApiKeyRequestUpdateApiKeyAnyOf | UpdateApiKeyRequestUpdateApiKeyAnyOfDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiKey, UpdateApiKeyErrorBody]:
        """Updates an existing API key's label and scopes

        Args:
            account_id: Account ID
            key_id: API Key ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/accounts/{account_id}/api-keys/{key_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("key_id", key_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateApiKeyRequestUpdateApiKeyAnyOf | UpdateApiKeyRequestUpdateApiKeyAnyOfDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[ApiKey],
            error_mapper=update_api_key_error_mapper,
            request_options=request_options,
        )


class AsyncApiKeysWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_api_key(
        self,
        account_id: UUID,
        body: CreateApiKeyRequest | CreateApiKeyRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V2AccountsApiKeysResponse, CreateApiKeyErrorBody]:
        """Creates a new API key with the specified scopes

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
            url_template=self._server.default("/v2/accounts/{account_id}/api-keys"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateApiKeyRequest | CreateApiKeyRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[V2AccountsApiKeysResponse],
            error_mapper=create_api_key_error_mapper,
            request_options=request_options,
        )

    async def delete_api_key(
        self, account_id: UUID, key_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteApiKeyErrorBody]:
        """Deletes an API key

        Args:
            account_id: Account ID
            key_id: API Key ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/api-keys/{key_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("key_id", key_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SuccessResponse],
            error_mapper=delete_api_key_error_mapper,
            request_options=request_options,
        )

    async def get_api_key(
        self, account_id: UUID, key_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiKey, GetApiKeyErrorBody]:
        """Returns a specific API key by ID

        Args:
            account_id: Account ID
            key_id: API Key ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/api-keys/{key_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("key_id", key_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[ApiKey],
            error_mapper=get_api_key_error_mapper,
            request_options=request_options,
        )

    async def get_api_keys(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedApiKeysResponse, GetApiKeysErrorBody]:
        """Returns a list of API keys for the account

        Args:
            account_id: Account ID
            limit: Maximum number of items to return
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/api-keys"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[PaginatedApiKeysResponse],
            error_mapper=get_api_keys_error_mapper,
            request_options=request_options,
        )

    async def update_api_key(
        self,
        account_id: UUID,
        key_id: UUID,
        body: UpdateApiKeyRequestUpdateApiKeyAnyOf | UpdateApiKeyRequestUpdateApiKeyAnyOfDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiKey, UpdateApiKeyErrorBody]:
        """Updates an existing API key's label and scopes

        Args:
            account_id: Account ID
            key_id: API Key ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/accounts/{account_id}/api-keys/{key_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("key_id", key_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateApiKeyRequestUpdateApiKeyAnyOf | UpdateApiKeyRequestUpdateApiKeyAnyOfDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[ApiKey],
            error_mapper=update_api_key_error_mapper,
            request_options=request_options,
        )
