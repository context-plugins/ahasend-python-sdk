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
from ..errors.create_campaign_template_error import (
    CreateCampaignTemplateErrorBody,
    create_campaign_template_error_mapper,
)
from ..errors.delete_campaign_template_error import (
    DeleteCampaignTemplateErrorBody,
    delete_campaign_template_error_mapper,
)
from ..errors.get_campaign_template_error import GetCampaignTemplateErrorBody, get_campaign_template_error_mapper
from ..errors.list_campaign_templates_error import ListCampaignTemplatesErrorBody, list_campaign_templates_error_mapper
from ..errors.update_campaign_template_error import (
    UpdateCampaignTemplateErrorBody,
    update_campaign_template_error_mapper,
)
from ..models.campaign_template import CampaignTemplate
from ..models.create_campaign_template_request import CreateCampaignTemplateRequest, CreateCampaignTemplateRequestDict
from ..models.paginated_campaign_templates_response import PaginatedCampaignTemplatesResponse
from ..models.success_response import SuccessResponse
from ..models.update_campaign_template_request import UpdateCampaignTemplateRequest, UpdateCampaignTemplateRequestDict
from ..server.server import Server


class CampaignTemplates:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CampaignTemplatesWithRawResponse(client, server, auth)

    def create_campaign_template(
        self,
        account_id: UUID,
        body: CreateCampaignTemplateRequest | CreateCampaignTemplateRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CampaignTemplate:
        """Creates a campaign template. A campaign template has no draft: what the request sets is what a campaign made
        from the template copies.

        ``content.mjml`` makes an ``advanced`` campaign template and ``content.html`` an ``html`` one. A campaign
        template with neither must name its ``editor``; without ``content`` it is created with an empty design, which
        the dashboard's editor opens. The editor never changes after create.

        MJML is compiled in strict mode, and HTML must use full ``https://`` URLs for its images and stylesheets: the
        API cannot upload files.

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
            Campaign template created

        Raises:
            ApiError: Invalid request: the body or a field. The message names the field and the problem. Unauthorized
                Missing ``templates:write`` scope Request in progress. This response always includes
                ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use that header
                tuple, not the human-readable message, to distinguish this retryable idempotency state from other HTTP
                409s. Idempotency key was already used with a different HTTP method, resolved request path, or request
                body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Too many requests
                Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.create_campaign_template(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def delete_campaign_template(
        self, account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Deletes a campaign template, as the dashboard does. Campaigns made from it keep their own copies, and a
        second delete answers 404.

        Args:
            account_id: Account ID
            template_id: Campaign template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Campaign template deleted

        Raises:
            ApiError: Invalid template_id Unauthorized Missing ``templates:delete`` scope Campaign template not found
                Too many requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.delete_campaign_template(account_id, template_id, request_options=request_options)
        )

    def get_campaign_template(
        self, account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> CampaignTemplate:
        """Returns one of the account's campaign templates with its content. A transactional template's ID is not
        addressable here and answers 404.

        Args:
            account_id: Account ID
            template_id: Campaign template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Campaign template

        Raises:
            ApiError: Invalid template_id Unauthorized Missing ``templates:read`` scope Campaign template not found Too
                many requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_campaign_template(account_id, template_id, request_options=request_options)
        )

    def list_campaign_templates(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PaginatedCampaignTemplatesResponse:
        """Returns a cursor-paginated list of the account's campaign templates, newest first. Transactional templates
        are a different resource and never appear here. Each campaign template is listed without its ``content``; Get
        Campaign Template returns it.

        Args:
            account_id: Account ID
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value from ``next_cursor`` in the response.
            before: Pagination cursor for the previous page. Provide the value from ``previous_cursor`` in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated campaign templates

        Raises:
            ApiError: Invalid limit or cursor Unauthorized Missing ``templates:read`` scope Too many requests Internal
                server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.list_campaign_templates(
                account_id, limit=limit, after=after, before=before, request_options=request_options
            ),
        )

    def update_campaign_template(
        self,
        account_id: UUID,
        template_id: UUID,
        body: UpdateCampaignTemplateRequest | UpdateCampaignTemplateRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CampaignTemplate:
        """Changes a campaign template's name, its content, or both. A field the request leaves out is neither changed
        nor checked. The change applies at once; campaigns already made from the template keep their own copies. A name
        or content equal to the stored one changes nothing, so the same request can be repeated safely. The editor never
        changes.

        The design of a ``simple`` campaign template can be changed only in the dashboard: send only ``content.text``
        for one. A design saved later in the dashboard, also from an editor opened before this request, replaces the
        design this request wrote.

        Args:
            account_id: Account ID
            template_id: Campaign template ID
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
            Campaign template updated

        Raises:
            ApiError: Invalid template_id, an invalid body or field, or a request with no changes. The message names the
                field and the problem. Unauthorized Missing ``templates:write`` scope Campaign template not found
                Request in progress. This response always includes ``Idempotent-Replayed: false`` and a positive integer
                ``Retry-After``. Clients must use that header tuple, not the human-readable message, to distinguish this
                retryable idempotency state from other HTTP 409s. Idempotency key was already used with a different HTTP
                method, resolved request path, or request body. This response includes neither ``Idempotent-Replayed``
                nor ``Retry-After``. Too many requests Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_campaign_template(
                account_id, template_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> CampaignTemplatesWithRawResponse:
        return self._with_raw_response


class AsyncCampaignTemplates:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCampaignTemplatesWithRawResponse(client, server, auth)

    async def create_campaign_template(
        self,
        account_id: UUID,
        body: CreateCampaignTemplateRequest | CreateCampaignTemplateRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CampaignTemplate:
        """Creates a campaign template. A campaign template has no draft: what the request sets is what a campaign made
        from the template copies.

        ``content.mjml`` makes an ``advanced`` campaign template and ``content.html`` an ``html`` one. A campaign
        template with neither must name its ``editor``; without ``content`` it is created with an empty design, which
        the dashboard's editor opens. The editor never changes after create.

        MJML is compiled in strict mode, and HTML must use full ``https://`` URLs for its images and stylesheets: the
        API cannot upload files.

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
            Campaign template created

        Raises:
            ApiError: Invalid request: the body or a field. The message names the field and the problem. Unauthorized
                Missing ``templates:write`` scope Request in progress. This response always includes
                ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use that header
                tuple, not the human-readable message, to distinguish this retryable idempotency state from other HTTP
                409s. Idempotency key was already used with a different HTTP method, resolved request path, or request
                body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Too many requests
                Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.create_campaign_template(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def delete_campaign_template(
        self, account_id: UUID, template_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Deletes a campaign template, as the dashboard does. Campaigns made from it keep their own copies, and a
        second delete answers 404.

        Args:
            account_id: Account ID
            template_id: Campaign template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Campaign template deleted

        Raises:
            ApiError: Invalid template_id Unauthorized Missing ``templates:delete`` scope Campaign template not found
                Too many requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_campaign_template(
                account_id, template_id, request_options=request_options
            ),
        )

    async def get_campaign_template(
        self, account_id: UUID, template_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CampaignTemplate:
        """Returns one of the account's campaign templates with its content. A transactional template's ID is not
        addressable here and answers 404.

        Args:
            account_id: Account ID
            template_id: Campaign template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Campaign template

        Raises:
            ApiError: Invalid template_id Unauthorized Missing ``templates:read`` scope Campaign template not found Too
                many requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_campaign_template(
                account_id, template_id, request_options=request_options
            ),
        )

    async def list_campaign_templates(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PaginatedCampaignTemplatesResponse:
        """Returns a cursor-paginated list of the account's campaign templates, newest first. Transactional templates
        are a different resource and never appear here. Each campaign template is listed without its ``content``; Get
        Campaign Template returns it.

        Args:
            account_id: Account ID
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value from ``next_cursor`` in the response.
            before: Pagination cursor for the previous page. Provide the value from ``previous_cursor`` in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated campaign templates

        Raises:
            ApiError: Invalid limit or cursor Unauthorized Missing ``templates:read`` scope Too many requests Internal
                server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.list_campaign_templates(
                account_id, limit=limit, after=after, before=before, request_options=request_options
            ),
        )

    async def update_campaign_template(
        self,
        account_id: UUID,
        template_id: UUID,
        body: UpdateCampaignTemplateRequest | UpdateCampaignTemplateRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CampaignTemplate:
        """Changes a campaign template's name, its content, or both. A field the request leaves out is neither changed
        nor checked. The change applies at once; campaigns already made from the template keep their own copies. A name
        or content equal to the stored one changes nothing, so the same request can be repeated safely. The editor never
        changes.

        The design of a ``simple`` campaign template can be changed only in the dashboard: send only ``content.text``
        for one. A design saved later in the dashboard, also from an editor opened before this request, replaces the
        design this request wrote.

        Args:
            account_id: Account ID
            template_id: Campaign template ID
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
            Campaign template updated

        Raises:
            ApiError: Invalid template_id, an invalid body or field, or a request with no changes. The message names the
                field and the problem. Unauthorized Missing ``templates:write`` scope Campaign template not found
                Request in progress. This response always includes ``Idempotent-Replayed: false`` and a positive integer
                ``Retry-After``. Clients must use that header tuple, not the human-readable message, to distinguish this
                retryable idempotency state from other HTTP 409s. Idempotency key was already used with a different HTTP
                method, resolved request path, or request body. This response includes neither ``Idempotent-Replayed``
                nor ``Retry-After``. Too many requests Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_campaign_template(
                account_id, template_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCampaignTemplatesWithRawResponse:
        return self._with_raw_response


class CampaignTemplatesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_campaign_template(
        self,
        account_id: UUID,
        body: CreateCampaignTemplateRequest | CreateCampaignTemplateRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CampaignTemplate, CreateCampaignTemplateErrorBody]:
        """Creates a campaign template. A campaign template has no draft: what the request sets is what a campaign made
        from the template copies.

        ``content.mjml`` makes an ``advanced`` campaign template and ``content.html`` an ``html`` one. A campaign
        template with neither must name its ``editor``; without ``content`` it is created with an empty design, which
        the dashboard's editor opens. The editor never changes after create.

        MJML is compiled in strict mode, and HTML must use full ``https://`` URLs for its images and stylesheets: the
        API cannot upload files.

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
            url_template=self._server.default("/v2/accounts/{account_id}/campaign-templates"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateCampaignTemplateRequest | CreateCampaignTemplateRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[CampaignTemplate],
            error_mapper=create_campaign_template_error_mapper,
            request_options=request_options,
        )

    def delete_campaign_template(
        self, account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteCampaignTemplateErrorBody]:
        """Deletes a campaign template, as the dashboard does. Campaigns made from it keep their own copies, and a
        second delete answers 404.

        Args:
            account_id: Account ID
            template_id: Campaign template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/campaign-templates/{template_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("template_id", template_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SuccessResponse],
            error_mapper=delete_campaign_template_error_mapper,
            request_options=request_options,
        )

    def get_campaign_template(
        self, account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CampaignTemplate, GetCampaignTemplateErrorBody]:
        """Returns one of the account's campaign templates with its content. A transactional template's ID is not
        addressable here and answers 404.

        Args:
            account_id: Account ID
            template_id: Campaign template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/campaign-templates/{template_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("template_id", template_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[CampaignTemplate],
            error_mapper=get_campaign_template_error_mapper,
            request_options=request_options,
        )

    def list_campaign_templates(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedCampaignTemplatesResponse, ListCampaignTemplatesErrorBody]:
        """Returns a cursor-paginated list of the account's campaign templates, newest first. Transactional templates
        are a different resource and never appear here. Each campaign template is listed without its ``content``; Get
        Campaign Template returns it.

        Args:
            account_id: Account ID
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value from ``next_cursor`` in the response.
            before: Pagination cursor for the previous page. Provide the value from ``previous_cursor`` in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/campaign-templates"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[PaginatedCampaignTemplatesResponse],
            error_mapper=list_campaign_templates_error_mapper,
            request_options=request_options,
        )

    def update_campaign_template(
        self,
        account_id: UUID,
        template_id: UUID,
        body: UpdateCampaignTemplateRequest | UpdateCampaignTemplateRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CampaignTemplate, UpdateCampaignTemplateErrorBody]:
        """Changes a campaign template's name, its content, or both. A field the request leaves out is neither changed
        nor checked. The change applies at once; campaigns already made from the template keep their own copies. A name
        or content equal to the stored one changes nothing, so the same request can be repeated safely. The editor never
        changes.

        The design of a ``simple`` campaign template can be changed only in the dashboard: send only ``content.text``
        for one. A design saved later in the dashboard, also from an editor opened before this request, replaces the
        design this request wrote.

        Args:
            account_id: Account ID
            template_id: Campaign template ID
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
            http_method="PUT",
            url_template=self._server.default("/v2/accounts/{account_id}/campaign-templates/{template_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("template_id", template_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[UpdateCampaignTemplateRequest | UpdateCampaignTemplateRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[CampaignTemplate],
            error_mapper=update_campaign_template_error_mapper,
            request_options=request_options,
        )


class AsyncCampaignTemplatesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_campaign_template(
        self,
        account_id: UUID,
        body: CreateCampaignTemplateRequest | CreateCampaignTemplateRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CampaignTemplate, CreateCampaignTemplateErrorBody]:
        """Creates a campaign template. A campaign template has no draft: what the request sets is what a campaign made
        from the template copies.

        ``content.mjml`` makes an ``advanced`` campaign template and ``content.html`` an ``html`` one. A campaign
        template with neither must name its ``editor``; without ``content`` it is created with an empty design, which
        the dashboard's editor opens. The editor never changes after create.

        MJML is compiled in strict mode, and HTML must use full ``https://`` URLs for its images and stylesheets: the
        API cannot upload files.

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
            url_template=self._server.default("/v2/accounts/{account_id}/campaign-templates"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateCampaignTemplateRequest | CreateCampaignTemplateRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[CampaignTemplate],
            error_mapper=create_campaign_template_error_mapper,
            request_options=request_options,
        )

    async def delete_campaign_template(
        self, account_id: UUID, template_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteCampaignTemplateErrorBody]:
        """Deletes a campaign template, as the dashboard does. Campaigns made from it keep their own copies, and a
        second delete answers 404.

        Args:
            account_id: Account ID
            template_id: Campaign template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/campaign-templates/{template_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("template_id", template_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SuccessResponse],
            error_mapper=delete_campaign_template_error_mapper,
            request_options=request_options,
        )

    async def get_campaign_template(
        self, account_id: UUID, template_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CampaignTemplate, GetCampaignTemplateErrorBody]:
        """Returns one of the account's campaign templates with its content. A transactional template's ID is not
        addressable here and answers 404.

        Args:
            account_id: Account ID
            template_id: Campaign template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/campaign-templates/{template_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("template_id", template_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[CampaignTemplate],
            error_mapper=get_campaign_template_error_mapper,
            request_options=request_options,
        )

    async def list_campaign_templates(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedCampaignTemplatesResponse, ListCampaignTemplatesErrorBody]:
        """Returns a cursor-paginated list of the account's campaign templates, newest first. Transactional templates
        are a different resource and never appear here. Each campaign template is listed without its ``content``; Get
        Campaign Template returns it.

        Args:
            account_id: Account ID
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value from ``next_cursor`` in the response.
            before: Pagination cursor for the previous page. Provide the value from ``previous_cursor`` in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/campaign-templates"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[PaginatedCampaignTemplatesResponse],
            error_mapper=list_campaign_templates_error_mapper,
            request_options=request_options,
        )

    async def update_campaign_template(
        self,
        account_id: UUID,
        template_id: UUID,
        body: UpdateCampaignTemplateRequest | UpdateCampaignTemplateRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CampaignTemplate, UpdateCampaignTemplateErrorBody]:
        """Changes a campaign template's name, its content, or both. A field the request leaves out is neither changed
        nor checked. The change applies at once; campaigns already made from the template keep their own copies. A name
        or content equal to the stored one changes nothing, so the same request can be repeated safely. The editor never
        changes.

        The design of a ``simple`` campaign template can be changed only in the dashboard: send only ``content.text``
        for one. A design saved later in the dashboard, also from an editor opened before this request, replaces the
        design this request wrote.

        Args:
            account_id: Account ID
            template_id: Campaign template ID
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
            http_method="PUT",
            url_template=self._server.default("/v2/accounts/{account_id}/campaign-templates/{template_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("template_id", template_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[UpdateCampaignTemplateRequest | UpdateCampaignTemplateRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[CampaignTemplate],
            error_mapper=update_campaign_template_error_mapper,
            request_options=request_options,
        )
