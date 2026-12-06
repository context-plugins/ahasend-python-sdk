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
from ..errors.add_account_member_error import AddAccountMemberErrorBody, add_account_member_error_mapper
from ..errors.get_account_error import GetAccountErrorBody, get_account_error_mapper
from ..errors.get_account_members_error import GetAccountMembersErrorBody, get_account_members_error_mapper
from ..errors.remove_account_member_error import RemoveAccountMemberErrorBody, remove_account_member_error_mapper
from ..errors.update_account_error import UpdateAccountErrorBody, update_account_error_mapper
from ..models.account import Account
from ..models.account_members_response import AccountMembersResponse
from ..models.add_member_request import AddMemberRequest, AddMemberRequestDict
from ..models.success_response import SuccessResponse
from ..models.update_account_request import UpdateAccountRequest, UpdateAccountRequestDict
from ..models.user_account import UserAccount
from ..server.server import Server


class Accounts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AccountsWithRawResponse(client, server, auth)

    def add_account_member(
        self,
        account_id: UUID,
        body: AddMemberRequest | AddMemberRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UserAccount:
        """Adds a new member to the account

        **Validation Requirements:**
        - ``email`` must be a valid email address
        - ``role`` must be one of: Administrator, Developer, Analyst, Billing Manager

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
            Member added successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Either the user is already a member of the account or the
                idempotency-key execution is in progress. The in-progress case is identified only by
                ``Idempotent-Replayed: false`` plus a positive integer ``Retry-After``. A new duplicate-member response
                has neither header; a stored replay of that response has ``Idempotent-Replayed: true``. The message is
                not a stable discriminator. Idempotency key was already used with a different HTTP method, resolved
                request path, or request body. This response includes neither ``Idempotent-Replayed`` nor
                ``Retry-After``. Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.add_account_member(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def get_account(self, account_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> Account:
        """Returns account information

        Args:
            account_id: Account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Account details

        Raises:
            ApiError: Bad request Unauthorized Forbidden Account not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_account(account_id, request_options=request_options))

    def get_account_members(
        self, account_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> AccountMembersResponse:
        """Returns a list of account members

        Args:
            account_id: Account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of account members

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(self._with_raw_response.get_account_members(account_id, request_options=request_options))

    def remove_account_member(
        self, account_id: UUID, user_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Removes a member from the account

        **Restrictions:**
        - You cannot delete yourself
        - You cannot delete the account owner

        Args:
            account_id: Account ID
            user_id: User ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Member removed successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Member not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.remove_account_member(account_id, user_id, request_options=request_options)
        )

    def update_account(
        self,
        account_id: UUID,
        body: UpdateAccountRequest | UpdateAccountRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Account:
        """Updates account settings

        **Validation Requirements:**
        - ``name`` must be maximum 255 characters
        - ``website`` must be a domain such as ``acme.com``, or an http(s) URL such as ``https://acme.com``; it is
            stored as the host, so ``https://acme.com/team`` is read back as ``acme.com``. Maximum 255 characters
        - ``message_metadata_retention`` must be between 1 and 30 days
        - ``message_data_retention`` must be between 0 and 30 days

        Args:
            account_id: Account ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Account updated successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Account not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.update_account(account_id, body, request_options=request_options))

    @property
    def with_raw_response(self) -> AccountsWithRawResponse:
        return self._with_raw_response


class AsyncAccounts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAccountsWithRawResponse(client, server, auth)

    async def add_account_member(
        self,
        account_id: UUID,
        body: AddMemberRequest | AddMemberRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UserAccount:
        """Adds a new member to the account

        **Validation Requirements:**
        - ``email`` must be a valid email address
        - ``role`` must be one of: Administrator, Developer, Analyst, Billing Manager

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
            Member added successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Either the user is already a member of the account or the
                idempotency-key execution is in progress. The in-progress case is identified only by
                ``Idempotent-Replayed: false`` plus a positive integer ``Retry-After``. A new duplicate-member response
                has neither header; a stored replay of that response has ``Idempotent-Replayed: true``. The message is
                not a stable discriminator. Idempotency key was already used with a different HTTP method, resolved
                request path, or request body. This response includes neither ``Idempotent-Replayed`` nor
                ``Retry-After``. Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.add_account_member(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def get_account(
        self, account_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Account:
        """Returns account information

        Args:
            account_id: Account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Account details

        Raises:
            ApiError: Bad request Unauthorized Forbidden Account not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.get_account(account_id, request_options=request_options))

    async def get_account_members(
        self, account_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AccountMembersResponse:
        """Returns a list of account members

        Args:
            account_id: Account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of account members

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(await self._with_raw_response.get_account_members(account_id, request_options=request_options))

    async def remove_account_member(
        self, account_id: UUID, user_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Removes a member from the account

        **Restrictions:**
        - You cannot delete yourself
        - You cannot delete the account owner

        Args:
            account_id: Account ID
            user_id: User ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Member removed successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Member not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.remove_account_member(account_id, user_id, request_options=request_options)
        )

    async def update_account(
        self,
        account_id: UUID,
        body: UpdateAccountRequest | UpdateAccountRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Account:
        """Updates account settings

        **Validation Requirements:**
        - ``name`` must be maximum 255 characters
        - ``website`` must be a domain such as ``acme.com``, or an http(s) URL such as ``https://acme.com``; it is
            stored as the host, so ``https://acme.com/team`` is read back as ``acme.com``. Maximum 255 characters
        - ``message_metadata_retention`` must be between 1 and 30 days
        - ``message_data_retention`` must be between 0 and 30 days

        Args:
            account_id: Account ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Account updated successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Account not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.update_account(account_id, body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAccountsWithRawResponse:
        return self._with_raw_response


class AccountsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_account_member(
        self,
        account_id: UUID,
        body: AddMemberRequest | AddMemberRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UserAccount, AddAccountMemberErrorBody]:
        """Adds a new member to the account

        **Validation Requirements:**
        - ``email`` must be a valid email address
        - ``role`` must be one of: Administrator, Developer, Analyst, Billing Manager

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
            url_template=self._server.default("/v2/accounts/{account_id}/members"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[AddMemberRequest | AddMemberRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[UserAccount],
            error_mapper=add_account_member_error_mapper,
            request_options=request_options,
        )

    def get_account(
        self, account_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Account, GetAccountErrorBody]:
        """Returns account information

        Args:
            account_id: Account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}"),
            path_params=[param[UUID]("account_id", account_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Account],
            error_mapper=get_account_error_mapper,
            request_options=request_options,
        )

    def get_account_members(
        self, account_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AccountMembersResponse, GetAccountMembersErrorBody]:
        """Returns a list of account members

        Args:
            account_id: Account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/members"),
            path_params=[param[UUID]("account_id", account_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[AccountMembersResponse],
            error_mapper=get_account_members_error_mapper,
            request_options=request_options,
        )

    def remove_account_member(
        self, account_id: UUID, user_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, RemoveAccountMemberErrorBody]:
        """Removes a member from the account

        **Restrictions:**
        - You cannot delete yourself
        - You cannot delete the account owner

        Args:
            account_id: Account ID
            user_id: User ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/members/{user_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("user_id", user_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SuccessResponse],
            error_mapper=remove_account_member_error_mapper,
            request_options=request_options,
        )

    def update_account(
        self,
        account_id: UUID,
        body: UpdateAccountRequest | UpdateAccountRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Account, UpdateAccountErrorBody]:
        """Updates account settings

        **Validation Requirements:**
        - ``name`` must be maximum 255 characters
        - ``website`` must be a domain such as ``acme.com``, or an http(s) URL such as ``https://acme.com``; it is
            stored as the host, so ``https://acme.com/team`` is read back as ``acme.com``. Maximum 255 characters
        - ``message_metadata_retention`` must be between 1 and 30 days
        - ``message_data_retention`` must be between 0 and 30 days

        Args:
            account_id: Account ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/accounts/{account_id}"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateAccountRequest | UpdateAccountRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Account],
            error_mapper=update_account_error_mapper,
            request_options=request_options,
        )


class AsyncAccountsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_account_member(
        self,
        account_id: UUID,
        body: AddMemberRequest | AddMemberRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UserAccount, AddAccountMemberErrorBody]:
        """Adds a new member to the account

        **Validation Requirements:**
        - ``email`` must be a valid email address
        - ``role`` must be one of: Administrator, Developer, Analyst, Billing Manager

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
            url_template=self._server.default("/v2/accounts/{account_id}/members"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[AddMemberRequest | AddMemberRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[UserAccount],
            error_mapper=add_account_member_error_mapper,
            request_options=request_options,
        )

    async def get_account(
        self, account_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Account, GetAccountErrorBody]:
        """Returns account information

        Args:
            account_id: Account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}"),
            path_params=[param[UUID]("account_id", account_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Account],
            error_mapper=get_account_error_mapper,
            request_options=request_options,
        )

    async def get_account_members(
        self, account_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AccountMembersResponse, GetAccountMembersErrorBody]:
        """Returns a list of account members

        Args:
            account_id: Account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/members"),
            path_params=[param[UUID]("account_id", account_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[AccountMembersResponse],
            error_mapper=get_account_members_error_mapper,
            request_options=request_options,
        )

    async def remove_account_member(
        self, account_id: UUID, user_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, RemoveAccountMemberErrorBody]:
        """Removes a member from the account

        **Restrictions:**
        - You cannot delete yourself
        - You cannot delete the account owner

        Args:
            account_id: Account ID
            user_id: User ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/members/{user_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("user_id", user_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SuccessResponse],
            error_mapper=remove_account_member_error_mapper,
            request_options=request_options,
        )

    async def update_account(
        self,
        account_id: UUID,
        body: UpdateAccountRequest | UpdateAccountRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Account, UpdateAccountErrorBody]:
        """Updates account settings

        **Validation Requirements:**
        - ``name`` must be maximum 255 characters
        - ``website`` must be a domain such as ``acme.com``, or an http(s) URL such as ``https://acme.com``; it is
            stored as the host, so ``https://acme.com/team`` is read back as ``acme.com``. Maximum 255 characters
        - ``message_metadata_retention`` must be between 1 and 30 days
        - ``message_data_retention`` must be between 0 and 30 days

        Args:
            account_id: Account ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/accounts/{account_id}"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateAccountRequest | UpdateAccountRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Account],
            error_mapper=update_account_error_mapper,
            request_options=request_options,
        )
