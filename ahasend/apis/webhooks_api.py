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
from ..errors.create_webhook_error import CreateWebhookErrorBody, create_webhook_error_mapper
from ..errors.delete_webhook_error import DeleteWebhookErrorBody, delete_webhook_error_mapper
from ..errors.get_webhook_error import GetWebhookErrorBody, get_webhook_error_mapper
from ..errors.get_webhooks_error import GetWebhooksErrorBody, get_webhooks_error_mapper
from ..errors.update_webhook_error import UpdateWebhookErrorBody, update_webhook_error_mapper
from ..models.create_webhook_request import CreateWebhookRequest, CreateWebhookRequestDict
from ..models.created_webhook import CreatedWebhook
from ..models.paginated_webhooks_response import PaginatedWebhooksResponse
from ..models.success_response import SuccessResponse
from ..models.update_webhook_request import UpdateWebhookRequest, UpdateWebhookRequestDict
from ..models.webhook import Webhook
from ..server.server import Server


class WebhooksApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WebhooksApiWithRawResponse(client, server, auth)

    def create_webhook(
        self,
        account_id: UUID,
        body: CreateWebhookRequest | CreateWebhookRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatedWebhook:
        """Creates a new webhook for event notifications. A ``scoped`` webhook requires at least one domain and the key
        must have write permission for every supplied domain. A ``global`` webhook requires ``webhooks:write:all``;
        supplied domains are accepted but ignored, and the response contains ``domains: []``.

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
            Webhook created successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Request in progress. This response always includes
                ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use that header
                tuple, not the human-readable message, to distinguish this retryable idempotency state from other HTTP
                409s. Idempotency key was already used with a different HTTP method, resolved request path, or request
                body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Internal server error
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.create_webhook(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def delete_webhook(
        self, account_id: UUID, webhook_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Deletes a webhook. Access requires the global delete role or a delete role matching at least one associated
        domain.

        Args:
            account_id: Account ID
            webhook_id: Webhook ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook deleted successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Webhook not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.delete_webhook(account_id, webhook_id, request_options=request_options))

    def get_webhook(
        self, account_id: UUID, webhook_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> Webhook:
        """Returns a specific webhook by ID. Access requires the global read role or a read role matching at least one
        associated domain.

        Args:
            account_id: Account ID
            webhook_id: Webhook ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook details

        Raises:
            ApiError: Bad request Unauthorized Forbidden Webhook not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_webhook(account_id, webhook_id, request_options=request_options))

    def get_webhooks(
        self,
        account_id: UUID,
        *,
        enabled: bool | None = None,
        on_reception: bool | None = None,
        on_delivered: bool | None = None,
        on_transient_error: bool | None = None,
        on_failed: bool | None = None,
        on_bounced: bool | None = None,
        on_suppressed: bool | None = None,
        on_opened: bool | None = None,
        on_clicked: bool | None = None,
        on_suppression_created: bool | None = None,
        on_dns_error: bool | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PaginatedWebhooksResponse:
        """Returns a list of webhooks for the account

        The global read role sees all webhooks. Domain-scoped read roles return only webhooks associated with at least
        one authorized domain.

        **Query Parameters:**
        - ``enabled``: Filter by enabled status
        - Event filters: ``on_reception``, ``on_delivered``, ``on_transient_error``, ``on_failed``, ``on_bounced``,
            ``on_suppressed``, ``on_opened``, ``on_clicked``, ``on_suppression_created``, ``on_dns_error``
        - ``limit``: Maximum number of items to return (1-100, default: 100)
        - ``after``: Pagination cursor for the next page
        - ``before``: Pagination cursor for the previous page

        Args:
            account_id: Account ID
            enabled: Filter by enabled status
            on_reception: Filter by reception event trigger
            on_delivered: Filter by delivery event trigger
            on_transient_error: Filter by transient error event trigger
            on_failed: Filter by failure event trigger
            on_bounced: Filter by bounce event trigger
            on_suppressed: Filter by suppression event trigger
            on_opened: Filter by open event trigger
            on_clicked: Filter by click event trigger
            on_suppression_created: Filter by suppression creation event trigger
            on_dns_error: Filter by DNS error event trigger
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of webhooks

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_webhooks(
                account_id,
                enabled=enabled,
                on_reception=on_reception,
                on_delivered=on_delivered,
                on_transient_error=on_transient_error,
                on_failed=on_failed,
                on_bounced=on_bounced,
                on_suppressed=on_suppressed,
                on_opened=on_opened,
                on_clicked=on_clicked,
                on_suppression_created=on_suppression_created,
                on_dns_error=on_dns_error,
                limit=limit,
                after=after,
                before=before,
                request_options=request_options,
            ),
        )

    def update_webhook(
        self,
        account_id: UUID,
        webhook_id: UUID,
        body: UpdateWebhookRequest | UpdateWebhookRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Webhook:
        """Updates an existing webhook. Omitted or null fields are unchanged. Omitted/null ``domains`` preserves
        associations, while ``[]`` clears the associations of a resulting-scoped webhook. Moving from global to scoped
        requires a non-empty ``domains`` array in the same request. Moving to global clears associations and ignores
        supplied domains.

        A domain-scoped key must be authorized for the existing webhook and every newly supplied domain; changing to
        global requires ``webhooks:write:all``.

        **Note:** The webhook secret is not updatable

        Args:
            account_id: Account ID
            webhook_id: Webhook ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook updated successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Webhook not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.update_webhook(account_id, webhook_id, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> WebhooksApiWithRawResponse:
        return self._with_raw_response


class AsyncWebhooksApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWebhooksApiWithRawResponse(client, server, auth)

    async def create_webhook(
        self,
        account_id: UUID,
        body: CreateWebhookRequest | CreateWebhookRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatedWebhook:
        """Creates a new webhook for event notifications. A ``scoped`` webhook requires at least one domain and the key
        must have write permission for every supplied domain. A ``global`` webhook requires ``webhooks:write:all``;
        supplied domains are accepted but ignored, and the response contains ``domains: []``.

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
            Webhook created successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Request in progress. This response always includes
                ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use that header
                tuple, not the human-readable message, to distinguish this retryable idempotency state from other HTTP
                409s. Idempotency key was already used with a different HTTP method, resolved request path, or request
                body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Internal server error
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.create_webhook(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def delete_webhook(
        self, account_id: UUID, webhook_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Deletes a webhook. Access requires the global delete role or a delete role matching at least one associated
        domain.

        Args:
            account_id: Account ID
            webhook_id: Webhook ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook deleted successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Webhook not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_webhook(account_id, webhook_id, request_options=request_options)
        )

    async def get_webhook(
        self, account_id: UUID, webhook_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Webhook:
        """Returns a specific webhook by ID. Access requires the global read role or a read role matching at least one
        associated domain.

        Args:
            account_id: Account ID
            webhook_id: Webhook ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook details

        Raises:
            ApiError: Bad request Unauthorized Forbidden Webhook not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_webhook(account_id, webhook_id, request_options=request_options)
        )

    async def get_webhooks(
        self,
        account_id: UUID,
        *,
        enabled: bool | None = None,
        on_reception: bool | None = None,
        on_delivered: bool | None = None,
        on_transient_error: bool | None = None,
        on_failed: bool | None = None,
        on_bounced: bool | None = None,
        on_suppressed: bool | None = None,
        on_opened: bool | None = None,
        on_clicked: bool | None = None,
        on_suppression_created: bool | None = None,
        on_dns_error: bool | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PaginatedWebhooksResponse:
        """Returns a list of webhooks for the account

        The global read role sees all webhooks. Domain-scoped read roles return only webhooks associated with at least
        one authorized domain.

        **Query Parameters:**
        - ``enabled``: Filter by enabled status
        - Event filters: ``on_reception``, ``on_delivered``, ``on_transient_error``, ``on_failed``, ``on_bounced``,
            ``on_suppressed``, ``on_opened``, ``on_clicked``, ``on_suppression_created``, ``on_dns_error``
        - ``limit``: Maximum number of items to return (1-100, default: 100)
        - ``after``: Pagination cursor for the next page
        - ``before``: Pagination cursor for the previous page

        Args:
            account_id: Account ID
            enabled: Filter by enabled status
            on_reception: Filter by reception event trigger
            on_delivered: Filter by delivery event trigger
            on_transient_error: Filter by transient error event trigger
            on_failed: Filter by failure event trigger
            on_bounced: Filter by bounce event trigger
            on_suppressed: Filter by suppression event trigger
            on_opened: Filter by open event trigger
            on_clicked: Filter by click event trigger
            on_suppression_created: Filter by suppression creation event trigger
            on_dns_error: Filter by DNS error event trigger
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of webhooks

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_webhooks(
                account_id,
                enabled=enabled,
                on_reception=on_reception,
                on_delivered=on_delivered,
                on_transient_error=on_transient_error,
                on_failed=on_failed,
                on_bounced=on_bounced,
                on_suppressed=on_suppressed,
                on_opened=on_opened,
                on_clicked=on_clicked,
                on_suppression_created=on_suppression_created,
                on_dns_error=on_dns_error,
                limit=limit,
                after=after,
                before=before,
                request_options=request_options,
            ),
        )

    async def update_webhook(
        self,
        account_id: UUID,
        webhook_id: UUID,
        body: UpdateWebhookRequest | UpdateWebhookRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Webhook:
        """Updates an existing webhook. Omitted or null fields are unchanged. Omitted/null ``domains`` preserves
        associations, while ``[]`` clears the associations of a resulting-scoped webhook. Moving from global to scoped
        requires a non-empty ``domains`` array in the same request. Moving to global clears associations and ignores
        supplied domains.

        A domain-scoped key must be authorized for the existing webhook and every newly supplied domain; changing to
        global requires ``webhooks:write:all``.

        **Note:** The webhook secret is not updatable

        Args:
            account_id: Account ID
            webhook_id: Webhook ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook updated successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Webhook not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.update_webhook(account_id, webhook_id, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncWebhooksApiWithRawResponse:
        return self._with_raw_response


class WebhooksApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_webhook(
        self,
        account_id: UUID,
        body: CreateWebhookRequest | CreateWebhookRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatedWebhook, CreateWebhookErrorBody]:
        """Creates a new webhook for event notifications. A ``scoped`` webhook requires at least one domain and the key
        must have write permission for every supplied domain. A ``global`` webhook requires ``webhooks:write:all``;
        supplied domains are accepted but ignored, and the response contains ``domains: []``.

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
            url_template=self._server.default("/v2/accounts/{account_id}/webhooks"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateWebhookRequest | CreateWebhookRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[CreatedWebhook],
            error_mapper=create_webhook_error_mapper,
            request_options=request_options,
        )

    def delete_webhook(
        self, account_id: UUID, webhook_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteWebhookErrorBody]:
        """Deletes a webhook. Access requires the global delete role or a delete role matching at least one associated
        domain.

        Args:
            account_id: Account ID
            webhook_id: Webhook ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/webhooks/{webhook_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("webhook_id", webhook_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[SuccessResponse],
            error_mapper=delete_webhook_error_mapper,
            request_options=request_options,
        )

    def get_webhook(
        self, account_id: UUID, webhook_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Webhook, GetWebhookErrorBody]:
        """Returns a specific webhook by ID. Access requires the global read role or a read role matching at least one
        associated domain.

        Args:
            account_id: Account ID
            webhook_id: Webhook ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/webhooks/{webhook_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("webhook_id", webhook_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[Webhook],
            error_mapper=get_webhook_error_mapper,
            request_options=request_options,
        )

    def get_webhooks(
        self,
        account_id: UUID,
        *,
        enabled: bool | None = None,
        on_reception: bool | None = None,
        on_delivered: bool | None = None,
        on_transient_error: bool | None = None,
        on_failed: bool | None = None,
        on_bounced: bool | None = None,
        on_suppressed: bool | None = None,
        on_opened: bool | None = None,
        on_clicked: bool | None = None,
        on_suppression_created: bool | None = None,
        on_dns_error: bool | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedWebhooksResponse, GetWebhooksErrorBody]:
        """Returns a list of webhooks for the account

        The global read role sees all webhooks. Domain-scoped read roles return only webhooks associated with at least
        one authorized domain.

        **Query Parameters:**
        - ``enabled``: Filter by enabled status
        - Event filters: ``on_reception``, ``on_delivered``, ``on_transient_error``, ``on_failed``, ``on_bounced``,
            ``on_suppressed``, ``on_opened``, ``on_clicked``, ``on_suppression_created``, ``on_dns_error``
        - ``limit``: Maximum number of items to return (1-100, default: 100)
        - ``after``: Pagination cursor for the next page
        - ``before``: Pagination cursor for the previous page

        Args:
            account_id: Account ID
            enabled: Filter by enabled status
            on_reception: Filter by reception event trigger
            on_delivered: Filter by delivery event trigger
            on_transient_error: Filter by transient error event trigger
            on_failed: Filter by failure event trigger
            on_bounced: Filter by bounce event trigger
            on_suppressed: Filter by suppression event trigger
            on_opened: Filter by open event trigger
            on_clicked: Filter by click event trigger
            on_suppression_created: Filter by suppression creation event trigger
            on_dns_error: Filter by DNS error event trigger
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/webhooks"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[bool | None]("enabled", enabled),
                param[bool | None]("on_reception", on_reception),
                param[bool | None]("on_delivered", on_delivered),
                param[bool | None]("on_transient_error", on_transient_error),
                param[bool | None]("on_failed", on_failed),
                param[bool | None]("on_bounced", on_bounced),
                param[bool | None]("on_suppressed", on_suppressed),
                param[bool | None]("on_opened", on_opened),
                param[bool | None]("on_clicked", on_clicked),
                param[bool | None]("on_suppression_created", on_suppression_created),
                param[bool | None]("on_dns_error", on_dns_error),
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[PaginatedWebhooksResponse],
            error_mapper=get_webhooks_error_mapper,
            request_options=request_options,
        )

    def update_webhook(
        self,
        account_id: UUID,
        webhook_id: UUID,
        body: UpdateWebhookRequest | UpdateWebhookRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Webhook, UpdateWebhookErrorBody]:
        """Updates an existing webhook. Omitted or null fields are unchanged. Omitted/null ``domains`` preserves
        associations, while ``[]`` clears the associations of a resulting-scoped webhook. Moving from global to scoped
        requires a non-empty ``domains`` array in the same request. Moving to global clears associations and ignores
        supplied domains.

        A domain-scoped key must be authorized for the existing webhook and every newly supplied domain; changing to
        global requires ``webhooks:write:all``.

        **Note:** The webhook secret is not updatable

        Args:
            account_id: Account ID
            webhook_id: Webhook ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/accounts/{account_id}/webhooks/{webhook_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("webhook_id", webhook_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateWebhookRequest | UpdateWebhookRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[Webhook],
            error_mapper=update_webhook_error_mapper,
            request_options=request_options,
        )


class AsyncWebhooksApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_webhook(
        self,
        account_id: UUID,
        body: CreateWebhookRequest | CreateWebhookRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatedWebhook, CreateWebhookErrorBody]:
        """Creates a new webhook for event notifications. A ``scoped`` webhook requires at least one domain and the key
        must have write permission for every supplied domain. A ``global`` webhook requires ``webhooks:write:all``;
        supplied domains are accepted but ignored, and the response contains ``domains: []``.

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
            url_template=self._server.default("/v2/accounts/{account_id}/webhooks"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateWebhookRequest | CreateWebhookRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[CreatedWebhook],
            error_mapper=create_webhook_error_mapper,
            request_options=request_options,
        )

    async def delete_webhook(
        self, account_id: UUID, webhook_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteWebhookErrorBody]:
        """Deletes a webhook. Access requires the global delete role or a delete role matching at least one associated
        domain.

        Args:
            account_id: Account ID
            webhook_id: Webhook ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/webhooks/{webhook_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("webhook_id", webhook_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[SuccessResponse],
            error_mapper=delete_webhook_error_mapper,
            request_options=request_options,
        )

    async def get_webhook(
        self, account_id: UUID, webhook_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Webhook, GetWebhookErrorBody]:
        """Returns a specific webhook by ID. Access requires the global read role or a read role matching at least one
        associated domain.

        Args:
            account_id: Account ID
            webhook_id: Webhook ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/webhooks/{webhook_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("webhook_id", webhook_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[Webhook],
            error_mapper=get_webhook_error_mapper,
            request_options=request_options,
        )

    async def get_webhooks(
        self,
        account_id: UUID,
        *,
        enabled: bool | None = None,
        on_reception: bool | None = None,
        on_delivered: bool | None = None,
        on_transient_error: bool | None = None,
        on_failed: bool | None = None,
        on_bounced: bool | None = None,
        on_suppressed: bool | None = None,
        on_opened: bool | None = None,
        on_clicked: bool | None = None,
        on_suppression_created: bool | None = None,
        on_dns_error: bool | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedWebhooksResponse, GetWebhooksErrorBody]:
        """Returns a list of webhooks for the account

        The global read role sees all webhooks. Domain-scoped read roles return only webhooks associated with at least
        one authorized domain.

        **Query Parameters:**
        - ``enabled``: Filter by enabled status
        - Event filters: ``on_reception``, ``on_delivered``, ``on_transient_error``, ``on_failed``, ``on_bounced``,
            ``on_suppressed``, ``on_opened``, ``on_clicked``, ``on_suppression_created``, ``on_dns_error``
        - ``limit``: Maximum number of items to return (1-100, default: 100)
        - ``after``: Pagination cursor for the next page
        - ``before``: Pagination cursor for the previous page

        Args:
            account_id: Account ID
            enabled: Filter by enabled status
            on_reception: Filter by reception event trigger
            on_delivered: Filter by delivery event trigger
            on_transient_error: Filter by transient error event trigger
            on_failed: Filter by failure event trigger
            on_bounced: Filter by bounce event trigger
            on_suppressed: Filter by suppression event trigger
            on_opened: Filter by open event trigger
            on_clicked: Filter by click event trigger
            on_suppression_created: Filter by suppression creation event trigger
            on_dns_error: Filter by DNS error event trigger
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/webhooks"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[bool | None]("enabled", enabled),
                param[bool | None]("on_reception", on_reception),
                param[bool | None]("on_delivered", on_delivered),
                param[bool | None]("on_transient_error", on_transient_error),
                param[bool | None]("on_failed", on_failed),
                param[bool | None]("on_bounced", on_bounced),
                param[bool | None]("on_suppressed", on_suppressed),
                param[bool | None]("on_opened", on_opened),
                param[bool | None]("on_clicked", on_clicked),
                param[bool | None]("on_suppression_created", on_suppression_created),
                param[bool | None]("on_dns_error", on_dns_error),
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[PaginatedWebhooksResponse],
            error_mapper=get_webhooks_error_mapper,
            request_options=request_options,
        )

    async def update_webhook(
        self,
        account_id: UUID,
        webhook_id: UUID,
        body: UpdateWebhookRequest | UpdateWebhookRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Webhook, UpdateWebhookErrorBody]:
        """Updates an existing webhook. Omitted or null fields are unchanged. Omitted/null ``domains`` preserves
        associations, while ``[]`` clears the associations of a resulting-scoped webhook. Moving from global to scoped
        requires a non-empty ``domains`` array in the same request. Moving to global clears associations and ignores
        supplied domains.

        A domain-scoped key must be authorized for the existing webhook and every newly supplied domain; changing to
        global requires ``webhooks:write:all``.

        **Note:** The webhook secret is not updatable

        Args:
            account_id: Account ID
            webhook_id: Webhook ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/accounts/{account_id}/webhooks/{webhook_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("webhook_id", webhook_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateWebhookRequest | UpdateWebhookRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[Webhook],
            error_mapper=update_webhook_error_mapper,
            request_options=request_options,
        )
