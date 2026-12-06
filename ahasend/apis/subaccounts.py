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
from ..errors.create_sub_account_api_key_error import (
    CreateSubAccountApiKeyErrorBody,
    create_sub_account_api_key_error_mapper,
)
from ..errors.create_sub_account_error import CreateSubAccountErrorBody, create_sub_account_error_mapper
from ..errors.delete_sub_account_api_key_error import (
    DeleteSubAccountApiKeyErrorBody,
    delete_sub_account_api_key_error_mapper,
)
from ..errors.delete_sub_account_error import DeleteSubAccountErrorBody, delete_sub_account_error_mapper
from ..errors.get_sub_account_api_key_error import GetSubAccountApiKeyErrorBody, get_sub_account_api_key_error_mapper
from ..errors.get_sub_account_error import GetSubAccountErrorBody, get_sub_account_error_mapper
from ..errors.get_sub_accounts_usage_error import GetSubAccountsUsageErrorBody, get_sub_accounts_usage_error_mapper
from ..errors.list_sub_account_api_keys_error import (
    ListSubAccountApiKeysErrorBody,
    list_sub_account_api_keys_error_mapper,
)
from ..errors.list_sub_accounts_error import ListSubAccountsErrorBody, list_sub_accounts_error_mapper
from ..errors.suspend_sub_account_error import SuspendSubAccountErrorBody, suspend_sub_account_error_mapper
from ..errors.unpause_sub_account_domain_error import (
    UnpauseSubAccountDomainErrorBody,
    unpause_sub_account_domain_error_mapper,
)
from ..errors.unsuspend_sub_account_error import UnsuspendSubAccountErrorBody, unsuspend_sub_account_error_mapper
from ..errors.update_sub_account_api_key_error import (
    UpdateSubAccountApiKeyErrorBody,
    update_sub_account_api_key_error_mapper,
)
from ..errors.update_sub_account_error import UpdateSubAccountErrorBody, update_sub_account_error_mapper
from ..models.api_key import ApiKey
from ..models.create_api_key_request import CreateApiKeyRequest, CreateApiKeyRequestDict
from ..models.create_sub_account_request import CreateSubAccountRequest, CreateSubAccountRequestDict
from ..models.domain import Domain
from ..models.paginated_api_keys_response import PaginatedApiKeysResponse
from ..models.paginated_sub_accounts_response import PaginatedSubAccountsResponse
from ..models.sub_account import SubAccount
from ..models.sub_account_usage_response import SubAccountUsageResponse
from ..models.success_response import SuccessResponse
from ..models.suspend_sub_account_request import SuspendSubAccountRequest, SuspendSubAccountRequestDict
from ..models.unions.update_api_key_request_update_api_key_any_of import (
    UpdateApiKeyRequestUpdateApiKeyAnyOf,
    UpdateApiKeyRequestUpdateApiKeyAnyOfDict,
)
from ..models.unions.update_sub_account_request_update_sub_account_any_of import (
    UpdateSubAccountRequestUpdateSubAccountAnyOf,
    UpdateSubAccountRequestUpdateSubAccountAnyOfDict,
)
from ..models.v2_accounts_sub_accounts_api_keys_response import V2AccountsSubAccountsApiKeysResponse
from ..server.server import Server


class Subaccounts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SubaccountsWithRawResponse(client, server, auth)

    def create_sub_account(
        self,
        account_id: UUID,
        body: CreateSubAccountRequest | CreateSubAccountRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SubAccount:
        """Creates a new sub account under the parent account

        Args:
            account_id: Parent account ID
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
            Sub account created successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Parent account not found Request in progress. This response
                always includes ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use
                that header tuple, not the human-readable message, to distinguish this retryable idempotency state from
                other HTTP 409s. Idempotency key was already used with a different HTTP method, resolved request path,
                or request body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Internal
                server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.create_sub_account(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def create_sub_account_api_key(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        body: CreateApiKeyRequest | CreateApiKeyRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V2AccountsSubAccountsApiKeysResponse:
        """Creates an API key owned by the sub account. Parent credentials must belong to the parent account and include
        ``sub-account-api-keys:write``; sub-account credentials cannot manage nested API keys. The returned
        ``secret_key`` authenticates as the child account and should be stored immediately.

        Bootstrap example:
        1. Create the sub account with ``POST /v2/accounts/{account_id}/sub-accounts`` and a unique ``Idempotency-Key``.
        2. Create the bootstrap child API key with this endpoint and a different unique ``Idempotency-Key``.
        3. Store the one-time ``secret_key`` from the ``201`` response. Exact idempotent replays within 5 minutes return
            the same ``secret_key``.
        4. Use that child secret with the child ``sub_account_id`` as the ``account_id`` on ordinary v2 routes.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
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
            Sub-account API key created successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Sub account not found under the parent account Request in
                progress. This response always includes ``Idempotent-Replayed: false`` and a positive integer
                ``Retry-After``. Clients must use that header tuple, not the human-readable message, to distinguish this
                retryable idempotency state from other HTTP 409s. Idempotency key was already used with a different HTTP
                method, resolved request path, or request body. This response includes neither ``Idempotent-Replayed``
                nor ``Retry-After``. Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.create_sub_account_api_key(
                account_id, sub_account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def delete_sub_account(
        self, account_id: UUID, sub_account_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Soft-deletes a sub account under the parent account

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sub account deleted successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Sub account not found under the parent account Internal server
                error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.delete_sub_account(account_id, sub_account_id, request_options=request_options)
        )

    def delete_sub_account_api_key(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        key_id: UUID,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SuccessResponse:
        """Deletes an API key owned by a sub account.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            key_id: API key ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sub-account API key deleted successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden API key or sub account not found Internal server error
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.delete_sub_account_api_key(
                account_id, sub_account_id, key_id, request_options=request_options
            ),
        )

    def get_sub_account(
        self, account_id: UUID, sub_account_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> SubAccount:
        """Returns a specific sub account under the parent account

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sub account details

        Raises:
            ApiError: Bad request Unauthorized Forbidden Sub account not found under the parent account Internal server
                error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_sub_account(account_id, sub_account_id, request_options=request_options)
        )

    def get_sub_account_api_key(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        key_id: UUID,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiKey:
        """Returns a specific API key owned by a sub account. The ``secret_key`` field is omitted from read responses.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            key_id: API key ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sub-account API key details

        Raises:
            ApiError: Bad request Unauthorized Forbidden API key or sub account not found Internal server error
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_sub_account_api_key(
                account_id, sub_account_id, key_id, request_options=request_options
            ),
        )

    def get_sub_accounts_usage(
        self, account_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> SubAccountUsageResponse:
        """Returns current billing-period usage and proportional allocated cost for the parent and active sub accounts

        Args:
            account_id: Parent account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sub-account usage breakdown

        Raises:
            ApiError: Bad request Unauthorized Forbidden Parent account not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_sub_accounts_usage(account_id, request_options=request_options))

    def list_sub_account_api_keys(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PaginatedApiKeysResponse:
        """Returns a cursor-paginated list of API keys owned by a sub account. The ``secret_key`` field is omitted from
        list responses.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value from ``next_cursor`` in the response.
            before: Pagination cursor for the previous page. Provide the value from ``previous_cursor`` in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of sub-account API keys

        Raises:
            ApiError: Bad request Unauthorized Forbidden Sub account not found under the parent account Internal server
                error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.list_sub_account_api_keys(
                account_id, sub_account_id, limit=limit, after=after, before=before, request_options=request_options
            ),
        )

    def list_sub_accounts(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PaginatedSubAccountsResponse:
        """Returns a cursor-paginated list of sub accounts under the parent account. Soft-deleted sub accounts are not
        included; usage billed for sub accounts deleted during the current period is reported by the usage endpoint's
        ``removed_sub_accounts`` aggregate.

        Args:
            account_id: Parent account ID
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value from ``next_cursor`` in the response.
            before: Pagination cursor for the previous page. Provide the value from ``previous_cursor`` in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of sub accounts

        Raises:
            ApiError: Bad request Unauthorized Forbidden Parent account not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.list_sub_accounts(
                account_id, limit=limit, after=after, before=before, request_options=request_options
            ),
        )

    def suspend_sub_account(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        body: SuspendSubAccountRequest | SuspendSubAccountRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SubAccount:
        """Pauses sending on a sub account under the parent account. The status of the sub account becomes
        ``suspended``.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sub account paused successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Sub account not found under the parent account Internal server
                error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.suspend_sub_account(
                account_id, sub_account_id, body, request_options=request_options
            ),
        )

    def unpause_sub_account_domain(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        domain: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Domain:
        """Lifts the pause on a domain of a sub account under the parent account, so that the domain can send again. The
        call is idempotent: if sending from the domain is not paused, it changes nothing and returns the domain. A
        change of the pause can take some minutes to apply to new email.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            domain: Domain name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The domain, with sending not paused

        Raises:
            ApiError: Bad request Unauthorized Forbidden Sub account not found under the parent account, or domain not
                found in the sub account Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.unpause_sub_account_domain(
                account_id, sub_account_id, domain, request_options=request_options
            ),
        )

    def unsuspend_sub_account(
        self, account_id: UUID, sub_account_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> SubAccount:
        """Resumes sending on a paused sub account under the parent account

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sub account resumed successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden, or AhaSend paused the sub account. Only AhaSend support can
                resume that pause. Sub account not found under the parent account Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.unsuspend_sub_account(account_id, sub_account_id, request_options=request_options)
        )

    def update_sub_account(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        body: UpdateSubAccountRequestUpdateSubAccountAnyOf | UpdateSubAccountRequestUpdateSubAccountAnyOfDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SubAccount:
        """Updates a sub account's editable settings

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sub account updated successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Sub account not found under the parent account Internal server
                error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.update_sub_account(
                account_id, sub_account_id, body, request_options=request_options
            ),
        )

    def update_sub_account_api_key(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        key_id: UUID,
        body: UpdateApiKeyRequestUpdateApiKeyAnyOf | UpdateApiKeyRequestUpdateApiKeyAnyOfDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiKey:
        """Updates the label and scopes for an API key owned by a sub account. Updated scopes are validated against the
        child account.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            key_id: API key ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sub-account API key updated successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden API key or sub account not found Internal server error
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.update_sub_account_api_key(
                account_id, sub_account_id, key_id, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> SubaccountsWithRawResponse:
        return self._with_raw_response


class AsyncSubaccounts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSubaccountsWithRawResponse(client, server, auth)

    async def create_sub_account(
        self,
        account_id: UUID,
        body: CreateSubAccountRequest | CreateSubAccountRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SubAccount:
        """Creates a new sub account under the parent account

        Args:
            account_id: Parent account ID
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
            Sub account created successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Parent account not found Request in progress. This response
                always includes ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use
                that header tuple, not the human-readable message, to distinguish this retryable idempotency state from
                other HTTP 409s. Idempotency key was already used with a different HTTP method, resolved request path,
                or request body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Internal
                server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.create_sub_account(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def create_sub_account_api_key(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        body: CreateApiKeyRequest | CreateApiKeyRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V2AccountsSubAccountsApiKeysResponse:
        """Creates an API key owned by the sub account. Parent credentials must belong to the parent account and include
        ``sub-account-api-keys:write``; sub-account credentials cannot manage nested API keys. The returned
        ``secret_key`` authenticates as the child account and should be stored immediately.

        Bootstrap example:
        1. Create the sub account with ``POST /v2/accounts/{account_id}/sub-accounts`` and a unique ``Idempotency-Key``.
        2. Create the bootstrap child API key with this endpoint and a different unique ``Idempotency-Key``.
        3. Store the one-time ``secret_key`` from the ``201`` response. Exact idempotent replays within 5 minutes return
            the same ``secret_key``.
        4. Use that child secret with the child ``sub_account_id`` as the ``account_id`` on ordinary v2 routes.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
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
            Sub-account API key created successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Sub account not found under the parent account Request in
                progress. This response always includes ``Idempotent-Replayed: false`` and a positive integer
                ``Retry-After``. Clients must use that header tuple, not the human-readable message, to distinguish this
                retryable idempotency state from other HTTP 409s. Idempotency key was already used with a different HTTP
                method, resolved request path, or request body. This response includes neither ``Idempotent-Replayed``
                nor ``Retry-After``. Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.create_sub_account_api_key(
                account_id, sub_account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def delete_sub_account(
        self, account_id: UUID, sub_account_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Soft-deletes a sub account under the parent account

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sub account deleted successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Sub account not found under the parent account Internal server
                error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_sub_account(
                account_id, sub_account_id, request_options=request_options
            ),
        )

    async def delete_sub_account_api_key(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        key_id: UUID,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SuccessResponse:
        """Deletes an API key owned by a sub account.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            key_id: API key ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sub-account API key deleted successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden API key or sub account not found Internal server error
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_sub_account_api_key(
                account_id, sub_account_id, key_id, request_options=request_options
            ),
        )

    async def get_sub_account(
        self, account_id: UUID, sub_account_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SubAccount:
        """Returns a specific sub account under the parent account

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sub account details

        Raises:
            ApiError: Bad request Unauthorized Forbidden Sub account not found under the parent account Internal server
                error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_sub_account(account_id, sub_account_id, request_options=request_options)
        )

    async def get_sub_account_api_key(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        key_id: UUID,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiKey:
        """Returns a specific API key owned by a sub account. The ``secret_key`` field is omitted from read responses.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            key_id: API key ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sub-account API key details

        Raises:
            ApiError: Bad request Unauthorized Forbidden API key or sub account not found Internal server error
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_sub_account_api_key(
                account_id, sub_account_id, key_id, request_options=request_options
            ),
        )

    async def get_sub_accounts_usage(
        self, account_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SubAccountUsageResponse:
        """Returns current billing-period usage and proportional allocated cost for the parent and active sub accounts

        Args:
            account_id: Parent account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sub-account usage breakdown

        Raises:
            ApiError: Bad request Unauthorized Forbidden Parent account not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.get_sub_accounts_usage(account_id, request_options=request_options))

    async def list_sub_account_api_keys(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PaginatedApiKeysResponse:
        """Returns a cursor-paginated list of API keys owned by a sub account. The ``secret_key`` field is omitted from
        list responses.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value from ``next_cursor`` in the response.
            before: Pagination cursor for the previous page. Provide the value from ``previous_cursor`` in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of sub-account API keys

        Raises:
            ApiError: Bad request Unauthorized Forbidden Sub account not found under the parent account Internal server
                error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.list_sub_account_api_keys(
                account_id, sub_account_id, limit=limit, after=after, before=before, request_options=request_options
            ),
        )

    async def list_sub_accounts(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PaginatedSubAccountsResponse:
        """Returns a cursor-paginated list of sub accounts under the parent account. Soft-deleted sub accounts are not
        included; usage billed for sub accounts deleted during the current period is reported by the usage endpoint's
        ``removed_sub_accounts`` aggregate.

        Args:
            account_id: Parent account ID
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value from ``next_cursor`` in the response.
            before: Pagination cursor for the previous page. Provide the value from ``previous_cursor`` in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of sub accounts

        Raises:
            ApiError: Bad request Unauthorized Forbidden Parent account not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.list_sub_accounts(
                account_id, limit=limit, after=after, before=before, request_options=request_options
            ),
        )

    async def suspend_sub_account(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        body: SuspendSubAccountRequest | SuspendSubAccountRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SubAccount:
        """Pauses sending on a sub account under the parent account. The status of the sub account becomes
        ``suspended``.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sub account paused successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Sub account not found under the parent account Internal server
                error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.suspend_sub_account(
                account_id, sub_account_id, body, request_options=request_options
            ),
        )

    async def unpause_sub_account_domain(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        domain: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Domain:
        """Lifts the pause on a domain of a sub account under the parent account, so that the domain can send again. The
        call is idempotent: if sending from the domain is not paused, it changes nothing and returns the domain. A
        change of the pause can take some minutes to apply to new email.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            domain: Domain name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The domain, with sending not paused

        Raises:
            ApiError: Bad request Unauthorized Forbidden Sub account not found under the parent account, or domain not
                found in the sub account Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.unpause_sub_account_domain(
                account_id, sub_account_id, domain, request_options=request_options
            ),
        )

    async def unsuspend_sub_account(
        self, account_id: UUID, sub_account_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SubAccount:
        """Resumes sending on a paused sub account under the parent account

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sub account resumed successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden, or AhaSend paused the sub account. Only AhaSend support can
                resume that pause. Sub account not found under the parent account Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.unsuspend_sub_account(
                account_id, sub_account_id, request_options=request_options
            ),
        )

    async def update_sub_account(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        body: UpdateSubAccountRequestUpdateSubAccountAnyOf | UpdateSubAccountRequestUpdateSubAccountAnyOfDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SubAccount:
        """Updates a sub account's editable settings

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sub account updated successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Sub account not found under the parent account Internal server
                error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.update_sub_account(
                account_id, sub_account_id, body, request_options=request_options
            ),
        )

    async def update_sub_account_api_key(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        key_id: UUID,
        body: UpdateApiKeyRequestUpdateApiKeyAnyOf | UpdateApiKeyRequestUpdateApiKeyAnyOfDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiKey:
        """Updates the label and scopes for an API key owned by a sub account. Updated scopes are validated against the
        child account.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            key_id: API key ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sub-account API key updated successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden API key or sub account not found Internal server error
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.update_sub_account_api_key(
                account_id, sub_account_id, key_id, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSubaccountsWithRawResponse:
        return self._with_raw_response


class SubaccountsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_sub_account(
        self,
        account_id: UUID,
        body: CreateSubAccountRequest | CreateSubAccountRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SubAccount, CreateSubAccountErrorBody]:
        """Creates a new sub account under the parent account

        Args:
            account_id: Parent account ID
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
            url_template=self._server.default("/v2/accounts/{account_id}/sub-accounts"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateSubAccountRequest | CreateSubAccountRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SubAccount],
            error_mapper=create_sub_account_error_mapper,
            request_options=request_options,
        )

    def create_sub_account_api_key(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        body: CreateApiKeyRequest | CreateApiKeyRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V2AccountsSubAccountsApiKeysResponse, CreateSubAccountApiKeyErrorBody]:
        """Creates an API key owned by the sub account. Parent credentials must belong to the parent account and include
        ``sub-account-api-keys:write``; sub-account credentials cannot manage nested API keys. The returned
        ``secret_key`` authenticates as the child account and should be stored immediately.

        Bootstrap example:
        1. Create the sub account with ``POST /v2/accounts/{account_id}/sub-accounts`` and a unique ``Idempotency-Key``.
        2. Create the bootstrap child API key with this endpoint and a different unique ``Idempotency-Key``.
        3. Store the one-time ``secret_key`` from the ``201`` response. Exact idempotent replays within 5 minutes return
            the same ``secret_key``.
        4. Use that child secret with the child ``sub_account_id`` as the ``account_id`` on ordinary v2 routes.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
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
            url_template=self._server.default("/v2/accounts/{account_id}/sub-accounts/{sub_account_id}/api-keys"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("sub_account_id", sub_account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateApiKeyRequest | CreateApiKeyRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[V2AccountsSubAccountsApiKeysResponse],
            error_mapper=create_sub_account_api_key_error_mapper,
            request_options=request_options,
        )

    def delete_sub_account(
        self, account_id: UUID, sub_account_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteSubAccountErrorBody]:
        """Soft-deletes a sub account under the parent account

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/sub-accounts/{sub_account_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("sub_account_id", sub_account_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SuccessResponse],
            error_mapper=delete_sub_account_error_mapper,
            request_options=request_options,
        )

    def delete_sub_account_api_key(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        key_id: UUID,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SuccessResponse, DeleteSubAccountApiKeyErrorBody]:
        """Deletes an API key owned by a sub account.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            key_id: API key ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v2/accounts/{account_id}/sub-accounts/{sub_account_id}/api-keys/{key_id}"
            ),
            path_params=[
                param[UUID]("account_id", account_id),
                param[UUID]("sub_account_id", sub_account_id),
                param[UUID]("key_id", key_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SuccessResponse],
            error_mapper=delete_sub_account_api_key_error_mapper,
            request_options=request_options,
        )

    def get_sub_account(
        self, account_id: UUID, sub_account_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SubAccount, GetSubAccountErrorBody]:
        """Returns a specific sub account under the parent account

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/sub-accounts/{sub_account_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("sub_account_id", sub_account_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SubAccount],
            error_mapper=get_sub_account_error_mapper,
            request_options=request_options,
        )

    def get_sub_account_api_key(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        key_id: UUID,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiKey, GetSubAccountApiKeyErrorBody]:
        """Returns a specific API key owned by a sub account. The ``secret_key`` field is omitted from read responses.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            key_id: API key ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/accounts/{account_id}/sub-accounts/{sub_account_id}/api-keys/{key_id}"
            ),
            path_params=[
                param[UUID]("account_id", account_id),
                param[UUID]("sub_account_id", sub_account_id),
                param[UUID]("key_id", key_id),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[ApiKey],
            error_mapper=get_sub_account_api_key_error_mapper,
            request_options=request_options,
        )

    def get_sub_accounts_usage(
        self, account_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SubAccountUsageResponse, GetSubAccountsUsageErrorBody]:
        """Returns current billing-period usage and proportional allocated cost for the parent and active sub accounts

        Args:
            account_id: Parent account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/sub-accounts/usage"),
            path_params=[param[UUID]("account_id", account_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SubAccountUsageResponse],
            error_mapper=get_sub_accounts_usage_error_mapper,
            request_options=request_options,
        )

    def list_sub_account_api_keys(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedApiKeysResponse, ListSubAccountApiKeysErrorBody]:
        """Returns a cursor-paginated list of API keys owned by a sub account. The ``secret_key`` field is omitted from
        list responses.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value from ``next_cursor`` in the response.
            before: Pagination cursor for the previous page. Provide the value from ``previous_cursor`` in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/sub-accounts/{sub_account_id}/api-keys"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("sub_account_id", sub_account_id)],
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[PaginatedApiKeysResponse],
            error_mapper=list_sub_account_api_keys_error_mapper,
            request_options=request_options,
        )

    def list_sub_accounts(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedSubAccountsResponse, ListSubAccountsErrorBody]:
        """Returns a cursor-paginated list of sub accounts under the parent account. Soft-deleted sub accounts are not
        included; usage billed for sub accounts deleted during the current period is reported by the usage endpoint's
        ``removed_sub_accounts`` aggregate.

        Args:
            account_id: Parent account ID
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value from ``next_cursor`` in the response.
            before: Pagination cursor for the previous page. Provide the value from ``previous_cursor`` in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/sub-accounts"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[PaginatedSubAccountsResponse],
            error_mapper=list_sub_accounts_error_mapper,
            request_options=request_options,
        )

    def suspend_sub_account(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        body: SuspendSubAccountRequest | SuspendSubAccountRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SubAccount, SuspendSubAccountErrorBody]:
        """Pauses sending on a sub account under the parent account. The status of the sub account becomes
        ``suspended``.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/accounts/{account_id}/sub-accounts/{sub_account_id}/suspend"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("sub_account_id", sub_account_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SuspendSubAccountRequest | SuspendSubAccountRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SubAccount],
            error_mapper=suspend_sub_account_error_mapper,
            request_options=request_options,
        )

    def unpause_sub_account_domain(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        domain: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Domain, UnpauseSubAccountDomainErrorBody]:
        """Lifts the pause on a domain of a sub account under the parent account, so that the domain can send again. The
        call is idempotent: if sending from the domain is not paused, it changes nothing and returns the domain. A
        change of the pause can take some minutes to apply to new email.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            domain: Domain name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/accounts/{account_id}/sub-accounts/{sub_account_id}/domains/{domain}/unpause"
            ),
            path_params=[
                param[UUID]("account_id", account_id),
                param[UUID]("sub_account_id", sub_account_id),
                param[str]("domain", domain),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Domain],
            error_mapper=unpause_sub_account_domain_error_mapper,
            request_options=request_options,
        )

    def unsuspend_sub_account(
        self, account_id: UUID, sub_account_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SubAccount, UnsuspendSubAccountErrorBody]:
        """Resumes sending on a paused sub account under the parent account

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/accounts/{account_id}/sub-accounts/{sub_account_id}/unsuspend"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("sub_account_id", sub_account_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SubAccount],
            error_mapper=unsuspend_sub_account_error_mapper,
            request_options=request_options,
        )

    def update_sub_account(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        body: UpdateSubAccountRequestUpdateSubAccountAnyOf | UpdateSubAccountRequestUpdateSubAccountAnyOfDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SubAccount, UpdateSubAccountErrorBody]:
        """Updates a sub account's editable settings

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/accounts/{account_id}/sub-accounts/{sub_account_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("sub_account_id", sub_account_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                UpdateSubAccountRequestUpdateSubAccountAnyOf | UpdateSubAccountRequestUpdateSubAccountAnyOfDict
            ](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SubAccount],
            error_mapper=update_sub_account_error_mapper,
            request_options=request_options,
        )

    def update_sub_account_api_key(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        key_id: UUID,
        body: UpdateApiKeyRequestUpdateApiKeyAnyOf | UpdateApiKeyRequestUpdateApiKeyAnyOfDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiKey, UpdateSubAccountApiKeyErrorBody]:
        """Updates the label and scopes for an API key owned by a sub account. Updated scopes are validated against the
        child account.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            key_id: API key ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/v2/accounts/{account_id}/sub-accounts/{sub_account_id}/api-keys/{key_id}"
            ),
            path_params=[
                param[UUID]("account_id", account_id),
                param[UUID]("sub_account_id", sub_account_id),
                param[UUID]("key_id", key_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateApiKeyRequestUpdateApiKeyAnyOf | UpdateApiKeyRequestUpdateApiKeyAnyOfDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[ApiKey],
            error_mapper=update_sub_account_api_key_error_mapper,
            request_options=request_options,
        )


class AsyncSubaccountsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_sub_account(
        self,
        account_id: UUID,
        body: CreateSubAccountRequest | CreateSubAccountRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SubAccount, CreateSubAccountErrorBody]:
        """Creates a new sub account under the parent account

        Args:
            account_id: Parent account ID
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
            url_template=self._server.default("/v2/accounts/{account_id}/sub-accounts"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateSubAccountRequest | CreateSubAccountRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SubAccount],
            error_mapper=create_sub_account_error_mapper,
            request_options=request_options,
        )

    async def create_sub_account_api_key(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        body: CreateApiKeyRequest | CreateApiKeyRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V2AccountsSubAccountsApiKeysResponse, CreateSubAccountApiKeyErrorBody]:
        """Creates an API key owned by the sub account. Parent credentials must belong to the parent account and include
        ``sub-account-api-keys:write``; sub-account credentials cannot manage nested API keys. The returned
        ``secret_key`` authenticates as the child account and should be stored immediately.

        Bootstrap example:
        1. Create the sub account with ``POST /v2/accounts/{account_id}/sub-accounts`` and a unique ``Idempotency-Key``.
        2. Create the bootstrap child API key with this endpoint and a different unique ``Idempotency-Key``.
        3. Store the one-time ``secret_key`` from the ``201`` response. Exact idempotent replays within 5 minutes return
            the same ``secret_key``.
        4. Use that child secret with the child ``sub_account_id`` as the ``account_id`` on ordinary v2 routes.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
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
            url_template=self._server.default("/v2/accounts/{account_id}/sub-accounts/{sub_account_id}/api-keys"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("sub_account_id", sub_account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateApiKeyRequest | CreateApiKeyRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[V2AccountsSubAccountsApiKeysResponse],
            error_mapper=create_sub_account_api_key_error_mapper,
            request_options=request_options,
        )

    async def delete_sub_account(
        self, account_id: UUID, sub_account_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteSubAccountErrorBody]:
        """Soft-deletes a sub account under the parent account

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/sub-accounts/{sub_account_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("sub_account_id", sub_account_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SuccessResponse],
            error_mapper=delete_sub_account_error_mapper,
            request_options=request_options,
        )

    async def delete_sub_account_api_key(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        key_id: UUID,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SuccessResponse, DeleteSubAccountApiKeyErrorBody]:
        """Deletes an API key owned by a sub account.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            key_id: API key ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v2/accounts/{account_id}/sub-accounts/{sub_account_id}/api-keys/{key_id}"
            ),
            path_params=[
                param[UUID]("account_id", account_id),
                param[UUID]("sub_account_id", sub_account_id),
                param[UUID]("key_id", key_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SuccessResponse],
            error_mapper=delete_sub_account_api_key_error_mapper,
            request_options=request_options,
        )

    async def get_sub_account(
        self, account_id: UUID, sub_account_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SubAccount, GetSubAccountErrorBody]:
        """Returns a specific sub account under the parent account

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/sub-accounts/{sub_account_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("sub_account_id", sub_account_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SubAccount],
            error_mapper=get_sub_account_error_mapper,
            request_options=request_options,
        )

    async def get_sub_account_api_key(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        key_id: UUID,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiKey, GetSubAccountApiKeyErrorBody]:
        """Returns a specific API key owned by a sub account. The ``secret_key`` field is omitted from read responses.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            key_id: API key ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/accounts/{account_id}/sub-accounts/{sub_account_id}/api-keys/{key_id}"
            ),
            path_params=[
                param[UUID]("account_id", account_id),
                param[UUID]("sub_account_id", sub_account_id),
                param[UUID]("key_id", key_id),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[ApiKey],
            error_mapper=get_sub_account_api_key_error_mapper,
            request_options=request_options,
        )

    async def get_sub_accounts_usage(
        self, account_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SubAccountUsageResponse, GetSubAccountsUsageErrorBody]:
        """Returns current billing-period usage and proportional allocated cost for the parent and active sub accounts

        Args:
            account_id: Parent account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/sub-accounts/usage"),
            path_params=[param[UUID]("account_id", account_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SubAccountUsageResponse],
            error_mapper=get_sub_accounts_usage_error_mapper,
            request_options=request_options,
        )

    async def list_sub_account_api_keys(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedApiKeysResponse, ListSubAccountApiKeysErrorBody]:
        """Returns a cursor-paginated list of API keys owned by a sub account. The ``secret_key`` field is omitted from
        list responses.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value from ``next_cursor`` in the response.
            before: Pagination cursor for the previous page. Provide the value from ``previous_cursor`` in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/sub-accounts/{sub_account_id}/api-keys"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("sub_account_id", sub_account_id)],
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[PaginatedApiKeysResponse],
            error_mapper=list_sub_account_api_keys_error_mapper,
            request_options=request_options,
        )

    async def list_sub_accounts(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedSubAccountsResponse, ListSubAccountsErrorBody]:
        """Returns a cursor-paginated list of sub accounts under the parent account. Soft-deleted sub accounts are not
        included; usage billed for sub accounts deleted during the current period is reported by the usage endpoint's
        ``removed_sub_accounts`` aggregate.

        Args:
            account_id: Parent account ID
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value from ``next_cursor`` in the response.
            before: Pagination cursor for the previous page. Provide the value from ``previous_cursor`` in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/sub-accounts"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[PaginatedSubAccountsResponse],
            error_mapper=list_sub_accounts_error_mapper,
            request_options=request_options,
        )

    async def suspend_sub_account(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        body: SuspendSubAccountRequest | SuspendSubAccountRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SubAccount, SuspendSubAccountErrorBody]:
        """Pauses sending on a sub account under the parent account. The status of the sub account becomes
        ``suspended``.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/accounts/{account_id}/sub-accounts/{sub_account_id}/suspend"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("sub_account_id", sub_account_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SuspendSubAccountRequest | SuspendSubAccountRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SubAccount],
            error_mapper=suspend_sub_account_error_mapper,
            request_options=request_options,
        )

    async def unpause_sub_account_domain(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        domain: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Domain, UnpauseSubAccountDomainErrorBody]:
        """Lifts the pause on a domain of a sub account under the parent account, so that the domain can send again. The
        call is idempotent: if sending from the domain is not paused, it changes nothing and returns the domain. A
        change of the pause can take some minutes to apply to new email.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            domain: Domain name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/accounts/{account_id}/sub-accounts/{sub_account_id}/domains/{domain}/unpause"
            ),
            path_params=[
                param[UUID]("account_id", account_id),
                param[UUID]("sub_account_id", sub_account_id),
                param[str]("domain", domain),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Domain],
            error_mapper=unpause_sub_account_domain_error_mapper,
            request_options=request_options,
        )

    async def unsuspend_sub_account(
        self, account_id: UUID, sub_account_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SubAccount, UnsuspendSubAccountErrorBody]:
        """Resumes sending on a paused sub account under the parent account

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/accounts/{account_id}/sub-accounts/{sub_account_id}/unsuspend"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("sub_account_id", sub_account_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SubAccount],
            error_mapper=unsuspend_sub_account_error_mapper,
            request_options=request_options,
        )

    async def update_sub_account(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        body: UpdateSubAccountRequestUpdateSubAccountAnyOf | UpdateSubAccountRequestUpdateSubAccountAnyOfDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SubAccount, UpdateSubAccountErrorBody]:
        """Updates a sub account's editable settings

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/accounts/{account_id}/sub-accounts/{sub_account_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("sub_account_id", sub_account_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                UpdateSubAccountRequestUpdateSubAccountAnyOf | UpdateSubAccountRequestUpdateSubAccountAnyOfDict
            ](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SubAccount],
            error_mapper=update_sub_account_error_mapper,
            request_options=request_options,
        )

    async def update_sub_account_api_key(
        self,
        account_id: UUID,
        sub_account_id: UUID,
        key_id: UUID,
        body: UpdateApiKeyRequestUpdateApiKeyAnyOf | UpdateApiKeyRequestUpdateApiKeyAnyOfDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiKey, UpdateSubAccountApiKeyErrorBody]:
        """Updates the label and scopes for an API key owned by a sub account. Updated scopes are validated against the
        child account.

        Args:
            account_id: Parent account ID
            sub_account_id: Sub account ID
            key_id: API key ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/v2/accounts/{account_id}/sub-accounts/{sub_account_id}/api-keys/{key_id}"
            ),
            path_params=[
                param[UUID]("account_id", account_id),
                param[UUID]("sub_account_id", sub_account_id),
                param[UUID]("key_id", key_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateApiKeyRequestUpdateApiKeyAnyOf | UpdateApiKeyRequestUpdateApiKeyAnyOfDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[ApiKey],
            error_mapper=update_sub_account_api_key_error_mapper,
            request_options=request_options,
        )
