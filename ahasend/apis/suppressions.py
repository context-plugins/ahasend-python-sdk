from __future__ import annotations

from uuid import UUID, uuid4

from pydantic import EmailStr

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    RFC3339DateTime,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_suppression_error import CreateSuppressionErrorBody, create_suppression_error_mapper
from ..errors.delete_all_suppressions_error import DeleteAllSuppressionsErrorBody, delete_all_suppressions_error_mapper
from ..errors.delete_suppression_error import DeleteSuppressionErrorBody, delete_suppression_error_mapper
from ..errors.get_suppressions_error import GetSuppressionsErrorBody, get_suppressions_error_mapper
from ..models.create_suppression_request import CreateSuppressionRequest, CreateSuppressionRequestDict
from ..models.create_suppression_response import CreateSuppressionResponse
from ..models.paginated_suppressions_response import PaginatedSuppressionsResponse
from ..models.success_response import SuccessResponse
from ..server.server import Server


class Suppressions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SuppressionsWithRawResponse(client, server, auth)

    def create_suppression(
        self,
        account_id: UUID,
        body: CreateSuppressionRequest | CreateSuppressionRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSuppressionResponse:
        """Creates a new suppression for an email address

        **Validation Requirements:**
        - ``email`` must be a valid email address
        - ``expires_at`` must be in RFC3339 format
        - ``domain`` is optional - if not provided, applies to all account domains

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
            Suppression created successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Either the suppression already exists or the idempotency-key
                execution is in progress. The in-progress case is identified only by ``Idempotent-Replayed: false`` plus
                a positive integer ``Retry-After``. A new duplicate-suppression response has neither header; a stored
                replay of that response has ``Idempotent-Replayed: true``. The message is not a stable discriminator.
                Idempotency key was already used with a different HTTP method, resolved request path, or request body.
                This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Internal server error
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.create_suppression(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def delete_all_suppressions(
        self, account_id: UUID, *, domain: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Deletes the account's suppressions, except protected ones. A suppression is protected when the recipient made
        the decision themselves, by unsubscribing or by reporting the message as spam; those are kept. The response
        message reports how many were kept when any were.

        **Query Parameters:**
        - ``domain``: Optional domain filter to delete suppressions for specific domain only

        Args:
            account_id: Account ID
            domain: Optional domain filter
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Suppressions deleted successfully, protected ones kept

        Raises:
            ApiError: Bad request Unauthorized Forbidden Domain not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.delete_all_suppressions(account_id, domain=domain, request_options=request_options)
        )

    def delete_suppression(
        self,
        account_id: UUID,
        email: EmailStr,
        *,
        domain: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SuccessResponse:
        """Deletes suppressions for an email address

        **Query Parameters:**
        - ``email``: Required email address to delete from suppression list
        - ``domain``: Optional domain filter to delete suppressions for specific domain only

        Args:
            account_id: Account ID
            email: Email address
            domain: Optional domain filter
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Suppression deleted successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Suppression not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.delete_suppression(
                account_id, email, domain=domain, request_options=request_options
            ),
        )

    def get_suppressions(
        self,
        account_id: UUID,
        *,
        domain: str | None = None,
        email: EmailStr | None = None,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PaginatedSuppressionsResponse:
        """Returns a list of suppressions for the account

        **Query Parameters:**
        - ``domain``: Filter by domain (optional)
        - ``email``: Filter by email (optional)
        - ``from_time``: Filter suppressions created after this time (RFC3339 format, optional)
        - ``to_time``: Filter suppressions created before this time (RFC3339 format, optional)
        - ``limit``: Maximum number of items to return (1-100, default: 100)
        - ``after``: Pagination cursor for the next page
        - ``before``: Pagination cursor for the previous page

        Args:
            account_id: Account ID
            domain: Filter by domain
            email: Email address
            from_time: Filter suppressions created after this time (RFC3339 format)
            to_time: Filter suppressions created before this time (RFC3339 format)
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page. Provide the value provided in ``previous_cursor`` from the
                response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of suppressions

        Raises:
            ApiError: Bad request Unauthorized Forbidden Domain not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_suppressions(
                account_id,
                domain=domain,
                email=email,
                from_time=from_time,
                to_time=to_time,
                limit=limit,
                after=after,
                before=before,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> SuppressionsWithRawResponse:
        return self._with_raw_response


class AsyncSuppressions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSuppressionsWithRawResponse(client, server, auth)

    async def create_suppression(
        self,
        account_id: UUID,
        body: CreateSuppressionRequest | CreateSuppressionRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSuppressionResponse:
        """Creates a new suppression for an email address

        **Validation Requirements:**
        - ``email`` must be a valid email address
        - ``expires_at`` must be in RFC3339 format
        - ``domain`` is optional - if not provided, applies to all account domains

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
            Suppression created successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Either the suppression already exists or the idempotency-key
                execution is in progress. The in-progress case is identified only by ``Idempotent-Replayed: false`` plus
                a positive integer ``Retry-After``. A new duplicate-suppression response has neither header; a stored
                replay of that response has ``Idempotent-Replayed: true``. The message is not a stable discriminator.
                Idempotency key was already used with a different HTTP method, resolved request path, or request body.
                This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Internal server error
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.create_suppression(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def delete_all_suppressions(
        self, account_id: UUID, *, domain: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Deletes the account's suppressions, except protected ones. A suppression is protected when the recipient made
        the decision themselves, by unsubscribing or by reporting the message as spam; those are kept. The response
        message reports how many were kept when any were.

        **Query Parameters:**
        - ``domain``: Optional domain filter to delete suppressions for specific domain only

        Args:
            account_id: Account ID
            domain: Optional domain filter
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Suppressions deleted successfully, protected ones kept

        Raises:
            ApiError: Bad request Unauthorized Forbidden Domain not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_all_suppressions(
                account_id, domain=domain, request_options=request_options
            ),
        )

    async def delete_suppression(
        self,
        account_id: UUID,
        email: EmailStr,
        *,
        domain: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SuccessResponse:
        """Deletes suppressions for an email address

        **Query Parameters:**
        - ``email``: Required email address to delete from suppression list
        - ``domain``: Optional domain filter to delete suppressions for specific domain only

        Args:
            account_id: Account ID
            email: Email address
            domain: Optional domain filter
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Suppression deleted successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Suppression not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_suppression(
                account_id, email, domain=domain, request_options=request_options
            ),
        )

    async def get_suppressions(
        self,
        account_id: UUID,
        *,
        domain: str | None = None,
        email: EmailStr | None = None,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PaginatedSuppressionsResponse:
        """Returns a list of suppressions for the account

        **Query Parameters:**
        - ``domain``: Filter by domain (optional)
        - ``email``: Filter by email (optional)
        - ``from_time``: Filter suppressions created after this time (RFC3339 format, optional)
        - ``to_time``: Filter suppressions created before this time (RFC3339 format, optional)
        - ``limit``: Maximum number of items to return (1-100, default: 100)
        - ``after``: Pagination cursor for the next page
        - ``before``: Pagination cursor for the previous page

        Args:
            account_id: Account ID
            domain: Filter by domain
            email: Email address
            from_time: Filter suppressions created after this time (RFC3339 format)
            to_time: Filter suppressions created before this time (RFC3339 format)
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page. Provide the value provided in ``previous_cursor`` from the
                response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of suppressions

        Raises:
            ApiError: Bad request Unauthorized Forbidden Domain not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_suppressions(
                account_id,
                domain=domain,
                email=email,
                from_time=from_time,
                to_time=to_time,
                limit=limit,
                after=after,
                before=before,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSuppressionsWithRawResponse:
        return self._with_raw_response


class SuppressionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_suppression(
        self,
        account_id: UUID,
        body: CreateSuppressionRequest | CreateSuppressionRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSuppressionResponse, CreateSuppressionErrorBody]:
        """Creates a new suppression for an email address

        **Validation Requirements:**
        - ``email`` must be a valid email address
        - ``expires_at`` must be in RFC3339 format
        - ``domain`` is optional - if not provided, applies to all account domains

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
            url_template=self._server.default("/v2/accounts/{account_id}/suppressions"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateSuppressionRequest | CreateSuppressionRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[CreateSuppressionResponse],
            error_mapper=create_suppression_error_mapper,
            request_options=request_options,
        )

    def delete_all_suppressions(
        self, account_id: UUID, *, domain: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteAllSuppressionsErrorBody]:
        """Deletes the account's suppressions, except protected ones. A suppression is protected when the recipient made
        the decision themselves, by unsubscribing or by reporting the message as spam; those are kept. The response
        message reports how many were kept when any were.

        **Query Parameters:**
        - ``domain``: Optional domain filter to delete suppressions for specific domain only

        Args:
            account_id: Account ID
            domain: Optional domain filter
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/suppressions/all"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[param[str | None]("domain", domain)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SuccessResponse],
            error_mapper=delete_all_suppressions_error_mapper,
            request_options=request_options,
        )

    def delete_suppression(
        self,
        account_id: UUID,
        email: EmailStr,
        *,
        domain: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SuccessResponse, DeleteSuppressionErrorBody]:
        """Deletes suppressions for an email address

        **Query Parameters:**
        - ``email``: Required email address to delete from suppression list
        - ``domain``: Optional domain filter to delete suppressions for specific domain only

        Args:
            account_id: Account ID
            email: Email address
            domain: Optional domain filter
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/suppressions"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[param[EmailStr]("email", email), param[str | None]("domain", domain)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SuccessResponse],
            error_mapper=delete_suppression_error_mapper,
            request_options=request_options,
        )

    def get_suppressions(
        self,
        account_id: UUID,
        *,
        domain: str | None = None,
        email: EmailStr | None = None,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedSuppressionsResponse, GetSuppressionsErrorBody]:
        """Returns a list of suppressions for the account

        **Query Parameters:**
        - ``domain``: Filter by domain (optional)
        - ``email``: Filter by email (optional)
        - ``from_time``: Filter suppressions created after this time (RFC3339 format, optional)
        - ``to_time``: Filter suppressions created before this time (RFC3339 format, optional)
        - ``limit``: Maximum number of items to return (1-100, default: 100)
        - ``after``: Pagination cursor for the next page
        - ``before``: Pagination cursor for the previous page

        Args:
            account_id: Account ID
            domain: Filter by domain
            email: Email address
            from_time: Filter suppressions created after this time (RFC3339 format)
            to_time: Filter suppressions created before this time (RFC3339 format)
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page. Provide the value provided in ``previous_cursor`` from the
                response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/suppressions"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[str | None]("domain", domain),
                param[EmailStr | None]("email", email),
                param[RFC3339DateTime | None]("from_time", from_time),
                param[RFC3339DateTime | None]("to_time", to_time),
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[PaginatedSuppressionsResponse],
            error_mapper=get_suppressions_error_mapper,
            request_options=request_options,
        )


class AsyncSuppressionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_suppression(
        self,
        account_id: UUID,
        body: CreateSuppressionRequest | CreateSuppressionRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSuppressionResponse, CreateSuppressionErrorBody]:
        """Creates a new suppression for an email address

        **Validation Requirements:**
        - ``email`` must be a valid email address
        - ``expires_at`` must be in RFC3339 format
        - ``domain`` is optional - if not provided, applies to all account domains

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
            url_template=self._server.default("/v2/accounts/{account_id}/suppressions"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateSuppressionRequest | CreateSuppressionRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[CreateSuppressionResponse],
            error_mapper=create_suppression_error_mapper,
            request_options=request_options,
        )

    async def delete_all_suppressions(
        self, account_id: UUID, *, domain: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteAllSuppressionsErrorBody]:
        """Deletes the account's suppressions, except protected ones. A suppression is protected when the recipient made
        the decision themselves, by unsubscribing or by reporting the message as spam; those are kept. The response
        message reports how many were kept when any were.

        **Query Parameters:**
        - ``domain``: Optional domain filter to delete suppressions for specific domain only

        Args:
            account_id: Account ID
            domain: Optional domain filter
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/suppressions/all"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[param[str | None]("domain", domain)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SuccessResponse],
            error_mapper=delete_all_suppressions_error_mapper,
            request_options=request_options,
        )

    async def delete_suppression(
        self,
        account_id: UUID,
        email: EmailStr,
        *,
        domain: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SuccessResponse, DeleteSuppressionErrorBody]:
        """Deletes suppressions for an email address

        **Query Parameters:**
        - ``email``: Required email address to delete from suppression list
        - ``domain``: Optional domain filter to delete suppressions for specific domain only

        Args:
            account_id: Account ID
            email: Email address
            domain: Optional domain filter
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/suppressions"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[param[EmailStr]("email", email), param[str | None]("domain", domain)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SuccessResponse],
            error_mapper=delete_suppression_error_mapper,
            request_options=request_options,
        )

    async def get_suppressions(
        self,
        account_id: UUID,
        *,
        domain: str | None = None,
        email: EmailStr | None = None,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedSuppressionsResponse, GetSuppressionsErrorBody]:
        """Returns a list of suppressions for the account

        **Query Parameters:**
        - ``domain``: Filter by domain (optional)
        - ``email``: Filter by email (optional)
        - ``from_time``: Filter suppressions created after this time (RFC3339 format, optional)
        - ``to_time``: Filter suppressions created before this time (RFC3339 format, optional)
        - ``limit``: Maximum number of items to return (1-100, default: 100)
        - ``after``: Pagination cursor for the next page
        - ``before``: Pagination cursor for the previous page

        Args:
            account_id: Account ID
            domain: Filter by domain
            email: Email address
            from_time: Filter suppressions created after this time (RFC3339 format)
            to_time: Filter suppressions created before this time (RFC3339 format)
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page. Provide the value provided in ``previous_cursor`` from the
                response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/suppressions"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[str | None]("domain", domain),
                param[EmailStr | None]("email", email),
                param[RFC3339DateTime | None]("from_time", from_time),
                param[RFC3339DateTime | None]("to_time", to_time),
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[PaginatedSuppressionsResponse],
            error_mapper=get_suppressions_error_mapper,
            request_options=request_options,
        )
