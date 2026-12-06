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
from ..errors.create_route_error import CreateRouteErrorBody, create_route_error_mapper
from ..errors.delete_route_error import DeleteRouteErrorBody, delete_route_error_mapper
from ..errors.get_route_error import GetRouteErrorBody, get_route_error_mapper
from ..errors.get_routes_error import GetRoutesErrorBody, get_routes_error_mapper
from ..errors.update_route_error import UpdateRouteErrorBody, update_route_error_mapper
from ..models.create_route_request import CreateRouteRequest, CreateRouteRequestDict
from ..models.created_route import CreatedRoute
from ..models.paginated_routes_response import PaginatedRoutesResponse
from ..models.route import Route
from ..models.success_response import SuccessResponse
from ..models.update_route_request import UpdateRouteRequest, UpdateRouteRequestDict
from ..server.server import Server


class Routes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RoutesWithRawResponse(client, server, auth)

    def create_route(
        self,
        account_id: UUID,
        body: CreateRouteRequest | CreateRouteRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatedRoute:
        """Creates a new route for inbound email routing. Authorization uses the domain in ``recipient``: the global
        write role or its matching domain-specific write role is sufficient.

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
            Route created successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Request in progress. This response always includes
                ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use that header
                tuple, not the human-readable message, to distinguish this retryable idempotency state from other HTTP
                409s. Idempotency key was already used with a different HTTP method, resolved request path, or request
                body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Internal server error
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.create_route(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def delete_route(
        self, account_id: UUID, route_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Deletes a route. Access requires the global delete role or a delete role matching the route's recipient
        domain.

        Args:
            account_id: Account ID
            route_id: Route ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Route deleted successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Route not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.delete_route(account_id, route_id, request_options=request_options))

    def get_route(
        self, account_id: UUID, route_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> Route:
        """Returns a specific route by ID. Access requires the global read role or a read role matching the route's
        recipient domain.

        Args:
            account_id: Account ID
            route_id: Route ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Route details

        Raises:
            ApiError: Bad request Unauthorized Forbidden Route not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_route(account_id, route_id, request_options=request_options))

    def get_routes(
        self,
        account_id: UUID,
        *,
        domain: str | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PaginatedRoutesResponse:
        """Returns a list of routes for the account. A domain-scoped key must provide the matching ``domain`` query
        parameter; the global read role can list without that filter.

        Args:
            account_id: Account ID
            domain: Domain to filter routes by. Required when using a domain-scoped routes:read:{domain} API key.
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of routes

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_routes(
                account_id, domain=domain, limit=limit, after=after, before=before, request_options=request_options
            ),
        )

    def update_route(
        self,
        account_id: UUID,
        route_id: UUID,
        body: UpdateRouteRequest | UpdateRouteRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Route:
        """Updates an existing route. A domain-scoped key must authorize the existing recipient domain and, when
        ``recipient`` changes, the new domain; ``routes:write:all`` satisfies both checks.

        Args:
            account_id: Account ID
            route_id: Route ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Route updated successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Route not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.update_route(account_id, route_id, body, request_options=request_options))

    @property
    def with_raw_response(self) -> RoutesWithRawResponse:
        return self._with_raw_response


class AsyncRoutes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRoutesWithRawResponse(client, server, auth)

    async def create_route(
        self,
        account_id: UUID,
        body: CreateRouteRequest | CreateRouteRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatedRoute:
        """Creates a new route for inbound email routing. Authorization uses the domain in ``recipient``: the global
        write role or its matching domain-specific write role is sufficient.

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
            Route created successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Request in progress. This response always includes
                ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use that header
                tuple, not the human-readable message, to distinguish this retryable idempotency state from other HTTP
                409s. Idempotency key was already used with a different HTTP method, resolved request path, or request
                body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Internal server error
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.create_route(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def delete_route(
        self, account_id: UUID, route_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Deletes a route. Access requires the global delete role or a delete role matching the route's recipient
        domain.

        Args:
            account_id: Account ID
            route_id: Route ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Route deleted successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Route not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.delete_route(account_id, route_id, request_options=request_options))

    async def get_route(
        self, account_id: UUID, route_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Route:
        """Returns a specific route by ID. Access requires the global read role or a read role matching the route's
        recipient domain.

        Args:
            account_id: Account ID
            route_id: Route ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Route details

        Raises:
            ApiError: Bad request Unauthorized Forbidden Route not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.get_route(account_id, route_id, request_options=request_options))

    async def get_routes(
        self,
        account_id: UUID,
        *,
        domain: str | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PaginatedRoutesResponse:
        """Returns a list of routes for the account. A domain-scoped key must provide the matching ``domain`` query
        parameter; the global read role can list without that filter.

        Args:
            account_id: Account ID
            domain: Domain to filter routes by. Required when using a domain-scoped routes:read:{domain} API key.
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of routes

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_routes(
                account_id, domain=domain, limit=limit, after=after, before=before, request_options=request_options
            ),
        )

    async def update_route(
        self,
        account_id: UUID,
        route_id: UUID,
        body: UpdateRouteRequest | UpdateRouteRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Route:
        """Updates an existing route. A domain-scoped key must authorize the existing recipient domain and, when
        ``recipient`` changes, the new domain; ``routes:write:all`` satisfies both checks.

        Args:
            account_id: Account ID
            route_id: Route ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Route updated successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Route not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.update_route(account_id, route_id, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncRoutesWithRawResponse:
        return self._with_raw_response


class RoutesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_route(
        self,
        account_id: UUID,
        body: CreateRouteRequest | CreateRouteRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatedRoute, CreateRouteErrorBody]:
        """Creates a new route for inbound email routing. Authorization uses the domain in ``recipient``: the global
        write role or its matching domain-specific write role is sufficient.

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
            url_template=self._server.default("/v2/accounts/{account_id}/routes"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateRouteRequest | CreateRouteRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[CreatedRoute],
            error_mapper=create_route_error_mapper,
            request_options=request_options,
        )

    def delete_route(
        self, account_id: UUID, route_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteRouteErrorBody]:
        """Deletes a route. Access requires the global delete role or a delete role matching the route's recipient
        domain.

        Args:
            account_id: Account ID
            route_id: Route ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/routes/{route_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("route_id", route_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[SuccessResponse],
            error_mapper=delete_route_error_mapper,
            request_options=request_options,
        )

    def get_route(
        self, account_id: UUID, route_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Route, GetRouteErrorBody]:
        """Returns a specific route by ID. Access requires the global read role or a read role matching the route's
        recipient domain.

        Args:
            account_id: Account ID
            route_id: Route ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/routes/{route_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("route_id", route_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[Route],
            error_mapper=get_route_error_mapper,
            request_options=request_options,
        )

    def get_routes(
        self,
        account_id: UUID,
        *,
        domain: str | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedRoutesResponse, GetRoutesErrorBody]:
        """Returns a list of routes for the account. A domain-scoped key must provide the matching ``domain`` query
        parameter; the global read role can list without that filter.

        Args:
            account_id: Account ID
            domain: Domain to filter routes by. Required when using a domain-scoped routes:read:{domain} API key.
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/routes"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[str | None]("domain", domain),
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[PaginatedRoutesResponse],
            error_mapper=get_routes_error_mapper,
            request_options=request_options,
        )

    def update_route(
        self,
        account_id: UUID,
        route_id: UUID,
        body: UpdateRouteRequest | UpdateRouteRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Route, UpdateRouteErrorBody]:
        """Updates an existing route. A domain-scoped key must authorize the existing recipient domain and, when
        ``recipient`` changes, the new domain; ``routes:write:all`` satisfies both checks.

        Args:
            account_id: Account ID
            route_id: Route ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/accounts/{account_id}/routes/{route_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("route_id", route_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateRouteRequest | UpdateRouteRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[Route],
            error_mapper=update_route_error_mapper,
            request_options=request_options,
        )


class AsyncRoutesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_route(
        self,
        account_id: UUID,
        body: CreateRouteRequest | CreateRouteRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatedRoute, CreateRouteErrorBody]:
        """Creates a new route for inbound email routing. Authorization uses the domain in ``recipient``: the global
        write role or its matching domain-specific write role is sufficient.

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
            url_template=self._server.default("/v2/accounts/{account_id}/routes"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateRouteRequest | CreateRouteRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[CreatedRoute],
            error_mapper=create_route_error_mapper,
            request_options=request_options,
        )

    async def delete_route(
        self, account_id: UUID, route_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteRouteErrorBody]:
        """Deletes a route. Access requires the global delete role or a delete role matching the route's recipient
        domain.

        Args:
            account_id: Account ID
            route_id: Route ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/routes/{route_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("route_id", route_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[SuccessResponse],
            error_mapper=delete_route_error_mapper,
            request_options=request_options,
        )

    async def get_route(
        self, account_id: UUID, route_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Route, GetRouteErrorBody]:
        """Returns a specific route by ID. Access requires the global read role or a read role matching the route's
        recipient domain.

        Args:
            account_id: Account ID
            route_id: Route ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/routes/{route_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("route_id", route_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[Route],
            error_mapper=get_route_error_mapper,
            request_options=request_options,
        )

    async def get_routes(
        self,
        account_id: UUID,
        *,
        domain: str | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedRoutesResponse, GetRoutesErrorBody]:
        """Returns a list of routes for the account. A domain-scoped key must provide the matching ``domain`` query
        parameter; the global read role can list without that filter.

        Args:
            account_id: Account ID
            domain: Domain to filter routes by. Required when using a domain-scoped routes:read:{domain} API key.
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/routes"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[str | None]("domain", domain),
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[PaginatedRoutesResponse],
            error_mapper=get_routes_error_mapper,
            request_options=request_options,
        )

    async def update_route(
        self,
        account_id: UUID,
        route_id: UUID,
        body: UpdateRouteRequest | UpdateRouteRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Route, UpdateRouteErrorBody]:
        """Updates an existing route. A domain-scoped key must authorize the existing recipient domain and, when
        ``recipient`` changes, the new domain; ``routes:write:all`` satisfies both checks.

        Args:
            account_id: Account ID
            route_id: Route ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/accounts/{account_id}/routes/{route_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("route_id", route_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateRouteRequest | UpdateRouteRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[Route],
            error_mapper=update_route_error_mapper,
            request_options=request_options,
        )
