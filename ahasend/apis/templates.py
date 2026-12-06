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
from ..errors.create_template_error import CreateTemplateErrorBody, create_template_error_mapper
from ..errors.delete_template_error import DeleteTemplateErrorBody, delete_template_error_mapper
from ..errors.discard_template_draft_error import DiscardTemplateDraftErrorBody, discard_template_draft_error_mapper
from ..errors.get_template_draft_error import GetTemplateDraftErrorBody, get_template_draft_error_mapper
from ..errors.get_template_error import GetTemplateErrorBody, get_template_error_mapper
from ..errors.get_template_version_error import GetTemplateVersionErrorBody, get_template_version_error_mapper
from ..errors.list_template_versions_error import ListTemplateVersionsErrorBody, list_template_versions_error_mapper
from ..errors.list_templates_error import ListTemplatesErrorBody, list_templates_error_mapper
from ..errors.publish_template_error import PublishTemplateErrorBody, publish_template_error_mapper
from ..errors.restore_template_version_error import (
    RestoreTemplateVersionErrorBody,
    restore_template_version_error_mapper,
)
from ..errors.update_template_error import UpdateTemplateErrorBody, update_template_error_mapper
from ..models.create_template_request import CreateTemplateRequest, CreateTemplateRequestDict
from ..models.paginated_templates_response import PaginatedTemplatesResponse
from ..models.restore_template_version_request import RestoreTemplateVersionRequest, RestoreTemplateVersionRequestDict
from ..models.success_response import SuccessResponse
from ..models.template import Template
from ..models.template_draft import TemplateDraft
from ..models.template_version_detail import TemplateVersionDetail
from ..models.template_versions_response import TemplateVersionsResponse
from ..models.update_template_request import UpdateTemplateRequest, UpdateTemplateRequestDict
from ..server.server import Server


class Templates:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TemplatesWithRawResponse(client, server, auth)

    def create_template(
        self,
        account_id: UUID,
        body: CreateTemplateRequest | CreateTemplateRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Template:
        """Creates a transactional template. Its fields go to its draft, as a dashboard save does, so sends keep failing
        until it is published: pass ``publish: true`` to publish it in the same request, or call Publish Template.

        ``content.mjml`` makes an ``advanced`` template and ``content.html`` an ``html`` template. A template with
        neither must name its ``editor``. The editor never changes after create.

        MJML is compiled in strict mode, and HTML must use full ``https://`` URLs for its images and stylesheets: the
        API cannot upload files.

        A create with ``publish: true`` and nothing to publish is refused and creates nothing.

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
            Template created. The Template object is the published copy; ``has_draft`` says whether the request left a
            draft.

        Raises:
            ApiError: Invalid request: the body, a field, or a publish with nothing to publish. The message names the
                field and the problem. Unauthorized Missing ``templates:write`` scope Request in progress. This response
                always includes ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use
                that header tuple, not the human-readable message, to distinguish this retryable idempotency state from
                other HTTP 409s. Idempotency key was already used with a different HTTP method, resolved request path,
                or request body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Too many
                requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.create_template(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def delete_template(
        self, account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Deletes a transactional template, as the dashboard does. Sends of it fail from then on, and a second delete
        answers 404.

        Args:
            account_id: Account ID
            template_id: Template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Template deleted

        Raises:
            ApiError: Invalid template_id Unauthorized Missing ``templates:delete`` scope Template not found Too many
                requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.delete_template(account_id, template_id, request_options=request_options))

    def discard_template_draft(
        self, account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> Template:
        """Discards a template's draft, the changes saved in the dashboard or through the API that are not published
        yet. A template with no draft is answered as it is, so the request can be repeated safely.

        Args:
            account_id: Account ID
            template_id: Template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The template, with ``has_draft`` false

        Raises:
            ApiError: Invalid template_id Unauthorized Missing ``templates:write`` scope Template not found Too many
                requests Internal server error The template changed in the dashboard or through another request while
                this one was writing it, more often than the request retries by itself. Retry after ``Retry-After``
                seconds; on an operation that takes an ``Idempotency-Key``, retry with the same key. ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.discard_template_draft(account_id, template_id, request_options=request_options)
        )

    def get_template(
        self, account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> Template:
        """Returns one of the account's transactional templates: its published copy, which is what a send uses, with its
        content and the variable list a send has to satisfy. ``has_draft`` says whether changes are waiting to be
        published; Get Template Draft returns them. A campaign design's ID is not addressable here and answers 404.

        Args:
            account_id: Account ID
            template_id: Template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Template

        Raises:
            ApiError: Invalid template_id Unauthorized Missing ``templates:read`` scope Template not found Too many
                requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_template(account_id, template_id, request_options=request_options))

    def get_template_draft(
        self, account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> TemplateDraft:
        """Returns a template's draft: the changes saved in the dashboard or through the API that are not published yet.
        Sends use the published copy, which Get Template returns, until the draft is published.

        A template with no draft answers 404 ``template has no draft``; its ``has_draft`` is false.

        Args:
            account_id: Account ID
            template_id: Template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Template draft

        Raises:
            ApiError: Invalid template_id Unauthorized Missing ``templates:read`` scope Template not found (``template
                not found``), or the template has no draft (``template has no draft``) Too many requests Internal server
                error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_template_draft(account_id, template_id, request_options=request_options)
        )

    def get_template_version(
        self,
        account_id: UUID,
        template_id: UUID,
        version_id: UUID,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TemplateVersionDetail:
        """Returns one published version of a template with its content.

        Args:
            account_id: Account ID
            template_id: Template ID
            version_id: Version ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Template version

        Raises:
            ApiError: Invalid template_id or version_id Unauthorized Missing ``templates:read`` scope Template not found
                (``template not found``), or version not found (``template version not found``), also for a version of
                another template Too many requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_template_version(
                account_id, template_id, version_id, request_options=request_options
            ),
        )

    def list_template_versions(
        self, account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> TemplateVersionsResponse:
        """Returns a template's published versions, newest first, without their content. Every publish of a draft makes
        a version. A template keeps its 50 most recent versions, so the list is not paginated. Get Template Version
        returns one version with its content.

        Args:
            account_id: Account ID
            template_id: Template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Template versions

        Raises:
            ApiError: Invalid template_id Unauthorized Missing ``templates:read`` scope Template not found Too many
                requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.list_template_versions(account_id, template_id, request_options=request_options)
        )

    def list_templates(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PaginatedTemplatesResponse:
        """Returns a cursor-paginated list of the account's transactional templates, newest first. Campaign designs are
        a different resource and never appear here. Each template is listed without its ``content``; Get Template
        returns it.

        A template with no design yet is listed like any other; whether it can be sent is the send's answer, not this
        one.

        Args:
            account_id: Account ID
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value from ``next_cursor`` in the response.
            before: Pagination cursor for the previous page. Provide the value from ``previous_cursor`` in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated templates

        Raises:
            ApiError: Invalid limit or cursor Unauthorized Missing ``templates:read`` scope Too many requests Internal
                server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.list_templates(
                account_id, limit=limit, after=after, before=before, request_options=request_options
            ),
        )

    def publish_template(
        self,
        account_id: UUID,
        template_id: UUID,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Template:
        """Publishes a template's draft, so sends use it, and keeps it as a new version. The whole draft is published,
        including changes made in the dashboard. A template with no draft has nothing to publish and is answered as it
        is when its published copy has a body, so the request can be repeated safely.

        The operation takes no request body; one sent is ignored.

        Args:
            account_id: Account ID
            template_id: Template ID
            idempotency_key: Optional idempotency key for safe request retries. Must be a unique string for each logical
                request. An identical request with a completed stored outcome returns the original status and body. An
                in-progress execution returns 409, a changed method/path/body returns 422, and a released 5xx execution
                may run again. Keys for non-secret responses expire after 24 hours. API-key create responses include a
                one-time ``secret_key``, so successful encrypted replay responses for those operations expire after 5
                minutes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Template published

        Raises:
            ApiError: Invalid template_id, a template with nothing to publish (``template has no content to publish``),
                or a draft whose design holds a ``{{``, ``{%`` or ``{#`` that cannot be rendered Unauthorized Missing
                ``templates:write`` scope Template not found Request in progress. This response always includes
                ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use that header
                tuple, not the human-readable message, to distinguish this retryable idempotency state from other HTTP
                409s. Idempotency key was already used with a different HTTP method, resolved request path, or request
                body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Too many requests
                Internal server error The template changed in the dashboard or through another request while this one
                was writing it, more often than the request retries by itself. Retry after ``Retry-After`` seconds; on
                an operation that takes an ``Idempotency-Key``, retry with the same key. ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            self._with_raw_response.publish_template(
                account_id, template_id, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def restore_template_version(
        self,
        account_id: UUID,
        template_id: UUID,
        version_id: UUID,
        *,
        idempotency_key: str | None = None,
        body: RestoreTemplateVersionRequest | RestoreTemplateVersionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Template:
        """Restores a published version into the template's draft. With ``publish: true`` the draft is then published,
        as Publish Template does; a version the publish checks refuse is refused before the restore, and the draft is
        left as it was.

        Args:
            account_id: Account ID
            template_id: Template ID
            version_id: Version ID
            idempotency_key: Optional idempotency key for safe request retries. Must be a unique string for each logical
                request. An identical request with a completed stored outcome returns the original status and body. An
                in-progress execution returns 409, a changed method/path/body returns 422, and a released 5xx execution
                may run again. Keys for non-secret responses expire after 24 hours. API-key create responses include a
                one-time ``secret_key``, so successful encrypted replay responses for those operations expire after 5
                minutes.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Version restored. The Template object is the published copy; ``has_draft`` says whether a draft is left.

        Raises:
            ApiError: Invalid template_id or version_id, an invalid body, or a publish the publish checks refuse
                Unauthorized Missing ``templates:write`` scope Template not found (``template not found``), or version
                not found (``template version not found``), also for a version of another template Request in progress.
                This response always includes ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``.
                Clients must use that header tuple, not the human-readable message, to distinguish this retryable
                idempotency state from other HTTP 409s. Idempotency key was already used with a different HTTP method,
                resolved request path, or request body. This response includes neither ``Idempotent-Replayed`` nor
                ``Retry-After``. Too many requests Internal server error The template changed in the dashboard or
                through another request while this one was writing it, more often than the request retries by itself.
                Retry after ``Retry-After`` seconds; on an operation that takes an ``Idempotency-Key``, retry with the
                same key. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.restore_template_version(
                account_id,
                template_id,
                version_id,
                idempotency_key=idempotency_key,
                body=body,
                request_options=request_options,
            ),
        )

    def update_template(
        self,
        account_id: UUID,
        template_id: UUID,
        body: UpdateTemplateRequest | UpdateTemplateRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Template:
        """Changes a transactional template. Every field but ``name`` goes to the template's draft, the same draft the
        dashboard edits, and sends use the published copy until the draft is published: pass ``publish: true``, or call
        Publish Template. A publish publishes the whole draft, including changes made in the dashboard. A draft that
        ends up equal to the published copy is not kept, and a request that changes nothing changes nothing, so the same
        request can be repeated safely.

        ``name`` is not drafted: it changes when the request succeeds, as its last step. A field the request leaves out
        is neither changed nor checked, apart from a custom text kept beside a new design (see
        ``TemplateContentInput``).

        When the template changes in the dashboard or through another request while this one writes it, the request
        applies its fields again over the new draft. It answers 503 when that keeps happening; retry it.

        Args:
            account_id: Account ID
            template_id: Template ID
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
            Template updated. The Template object is the published copy; ``has_draft`` says whether a draft is left.

        Raises:
            ApiError: Invalid template_id, an invalid body or field, a request with no changes, or a publish with
                nothing to publish or a draft that cannot be rendered. The message names the field and the problem.
                Unauthorized Missing ``templates:write`` scope Template not found Request in progress. This response
                always includes ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use
                that header tuple, not the human-readable message, to distinguish this retryable idempotency state from
                other HTTP 409s. Idempotency key was already used with a different HTTP method, resolved request path,
                or request body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Too many
                requests Internal server error The template changed in the dashboard or through another request while
                this one was writing it, more often than the request retries by itself. Retry after ``Retry-After``
                seconds; on an operation that takes an ``Idempotency-Key``, retry with the same key. ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.update_template(
                account_id, template_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> TemplatesWithRawResponse:
        return self._with_raw_response


class AsyncTemplates:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTemplatesWithRawResponse(client, server, auth)

    async def create_template(
        self,
        account_id: UUID,
        body: CreateTemplateRequest | CreateTemplateRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Template:
        """Creates a transactional template. Its fields go to its draft, as a dashboard save does, so sends keep failing
        until it is published: pass ``publish: true`` to publish it in the same request, or call Publish Template.

        ``content.mjml`` makes an ``advanced`` template and ``content.html`` an ``html`` template. A template with
        neither must name its ``editor``. The editor never changes after create.

        MJML is compiled in strict mode, and HTML must use full ``https://`` URLs for its images and stylesheets: the
        API cannot upload files.

        A create with ``publish: true`` and nothing to publish is refused and creates nothing.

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
            Template created. The Template object is the published copy; ``has_draft`` says whether the request left a
            draft.

        Raises:
            ApiError: Invalid request: the body, a field, or a publish with nothing to publish. The message names the
                field and the problem. Unauthorized Missing ``templates:write`` scope Request in progress. This response
                always includes ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use
                that header tuple, not the human-readable message, to distinguish this retryable idempotency state from
                other HTTP 409s. Idempotency key was already used with a different HTTP method, resolved request path,
                or request body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Too many
                requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.create_template(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def delete_template(
        self, account_id: UUID, template_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Deletes a transactional template, as the dashboard does. Sends of it fail from then on, and a second delete
        answers 404.

        Args:
            account_id: Account ID
            template_id: Template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Template deleted

        Raises:
            ApiError: Invalid template_id Unauthorized Missing ``templates:delete`` scope Template not found Too many
                requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_template(account_id, template_id, request_options=request_options)
        )

    async def discard_template_draft(
        self, account_id: UUID, template_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Template:
        """Discards a template's draft, the changes saved in the dashboard or through the API that are not published
        yet. A template with no draft is answered as it is, so the request can be repeated safely.

        Args:
            account_id: Account ID
            template_id: Template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The template, with ``has_draft`` false

        Raises:
            ApiError: Invalid template_id Unauthorized Missing ``templates:write`` scope Template not found Too many
                requests Internal server error The template changed in the dashboard or through another request while
                this one was writing it, more often than the request retries by itself. Retry after ``Retry-After``
                seconds; on an operation that takes an ``Idempotency-Key``, retry with the same key. ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.discard_template_draft(
                account_id, template_id, request_options=request_options
            ),
        )

    async def get_template(
        self, account_id: UUID, template_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Template:
        """Returns one of the account's transactional templates: its published copy, which is what a send uses, with its
        content and the variable list a send has to satisfy. ``has_draft`` says whether changes are waiting to be
        published; Get Template Draft returns them. A campaign design's ID is not addressable here and answers 404.

        Args:
            account_id: Account ID
            template_id: Template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Template

        Raises:
            ApiError: Invalid template_id Unauthorized Missing ``templates:read`` scope Template not found Too many
                requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_template(account_id, template_id, request_options=request_options)
        )

    async def get_template_draft(
        self, account_id: UUID, template_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> TemplateDraft:
        """Returns a template's draft: the changes saved in the dashboard or through the API that are not published yet.
        Sends use the published copy, which Get Template returns, until the draft is published.

        A template with no draft answers 404 ``template has no draft``; its ``has_draft`` is false.

        Args:
            account_id: Account ID
            template_id: Template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Template draft

        Raises:
            ApiError: Invalid template_id Unauthorized Missing ``templates:read`` scope Template not found (``template
                not found``), or the template has no draft (``template has no draft``) Too many requests Internal server
                error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_template_draft(account_id, template_id, request_options=request_options)
        )

    async def get_template_version(
        self,
        account_id: UUID,
        template_id: UUID,
        version_id: UUID,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TemplateVersionDetail:
        """Returns one published version of a template with its content.

        Args:
            account_id: Account ID
            template_id: Template ID
            version_id: Version ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Template version

        Raises:
            ApiError: Invalid template_id or version_id Unauthorized Missing ``templates:read`` scope Template not found
                (``template not found``), or version not found (``template version not found``), also for a version of
                another template Too many requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_template_version(
                account_id, template_id, version_id, request_options=request_options
            ),
        )

    async def list_template_versions(
        self, account_id: UUID, template_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> TemplateVersionsResponse:
        """Returns a template's published versions, newest first, without their content. Every publish of a draft makes
        a version. A template keeps its 50 most recent versions, so the list is not paginated. Get Template Version
        returns one version with its content.

        Args:
            account_id: Account ID
            template_id: Template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Template versions

        Raises:
            ApiError: Invalid template_id Unauthorized Missing ``templates:read`` scope Template not found Too many
                requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.list_template_versions(
                account_id, template_id, request_options=request_options
            ),
        )

    async def list_templates(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PaginatedTemplatesResponse:
        """Returns a cursor-paginated list of the account's transactional templates, newest first. Campaign designs are
        a different resource and never appear here. Each template is listed without its ``content``; Get Template
        returns it.

        A template with no design yet is listed like any other; whether it can be sent is the send's answer, not this
        one.

        Args:
            account_id: Account ID
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value from ``next_cursor`` in the response.
            before: Pagination cursor for the previous page. Provide the value from ``previous_cursor`` in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated templates

        Raises:
            ApiError: Invalid limit or cursor Unauthorized Missing ``templates:read`` scope Too many requests Internal
                server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.list_templates(
                account_id, limit=limit, after=after, before=before, request_options=request_options
            ),
        )

    async def publish_template(
        self,
        account_id: UUID,
        template_id: UUID,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Template:
        """Publishes a template's draft, so sends use it, and keeps it as a new version. The whole draft is published,
        including changes made in the dashboard. A template with no draft has nothing to publish and is answered as it
        is when its published copy has a body, so the request can be repeated safely.

        The operation takes no request body; one sent is ignored.

        Args:
            account_id: Account ID
            template_id: Template ID
            idempotency_key: Optional idempotency key for safe request retries. Must be a unique string for each logical
                request. An identical request with a completed stored outcome returns the original status and body. An
                in-progress execution returns 409, a changed method/path/body returns 422, and a released 5xx execution
                may run again. Keys for non-secret responses expire after 24 hours. API-key create responses include a
                one-time ``secret_key``, so successful encrypted replay responses for those operations expire after 5
                minutes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Template published

        Raises:
            ApiError: Invalid template_id, a template with nothing to publish (``template has no content to publish``),
                or a draft whose design holds a ``{{``, ``{%`` or ``{#`` that cannot be rendered Unauthorized Missing
                ``templates:write`` scope Template not found Request in progress. This response always includes
                ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use that header
                tuple, not the human-readable message, to distinguish this retryable idempotency state from other HTTP
                409s. Idempotency key was already used with a different HTTP method, resolved request path, or request
                body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Too many requests
                Internal server error The template changed in the dashboard or through another request while this one
                was writing it, more often than the request retries by itself. Retry after ``Retry-After`` seconds; on
                an operation that takes an ``Idempotency-Key``, retry with the same key. ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            await self._with_raw_response.publish_template(
                account_id, template_id, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def restore_template_version(
        self,
        account_id: UUID,
        template_id: UUID,
        version_id: UUID,
        *,
        idempotency_key: str | None = None,
        body: RestoreTemplateVersionRequest | RestoreTemplateVersionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Template:
        """Restores a published version into the template's draft. With ``publish: true`` the draft is then published,
        as Publish Template does; a version the publish checks refuse is refused before the restore, and the draft is
        left as it was.

        Args:
            account_id: Account ID
            template_id: Template ID
            version_id: Version ID
            idempotency_key: Optional idempotency key for safe request retries. Must be a unique string for each logical
                request. An identical request with a completed stored outcome returns the original status and body. An
                in-progress execution returns 409, a changed method/path/body returns 422, and a released 5xx execution
                may run again. Keys for non-secret responses expire after 24 hours. API-key create responses include a
                one-time ``secret_key``, so successful encrypted replay responses for those operations expire after 5
                minutes.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Version restored. The Template object is the published copy; ``has_draft`` says whether a draft is left.

        Raises:
            ApiError: Invalid template_id or version_id, an invalid body, or a publish the publish checks refuse
                Unauthorized Missing ``templates:write`` scope Template not found (``template not found``), or version
                not found (``template version not found``), also for a version of another template Request in progress.
                This response always includes ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``.
                Clients must use that header tuple, not the human-readable message, to distinguish this retryable
                idempotency state from other HTTP 409s. Idempotency key was already used with a different HTTP method,
                resolved request path, or request body. This response includes neither ``Idempotent-Replayed`` nor
                ``Retry-After``. Too many requests Internal server error The template changed in the dashboard or
                through another request while this one was writing it, more often than the request retries by itself.
                Retry after ``Retry-After`` seconds; on an operation that takes an ``Idempotency-Key``, retry with the
                same key. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.restore_template_version(
                account_id,
                template_id,
                version_id,
                idempotency_key=idempotency_key,
                body=body,
                request_options=request_options,
            ),
        )

    async def update_template(
        self,
        account_id: UUID,
        template_id: UUID,
        body: UpdateTemplateRequest | UpdateTemplateRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Template:
        """Changes a transactional template. Every field but ``name`` goes to the template's draft, the same draft the
        dashboard edits, and sends use the published copy until the draft is published: pass ``publish: true``, or call
        Publish Template. A publish publishes the whole draft, including changes made in the dashboard. A draft that
        ends up equal to the published copy is not kept, and a request that changes nothing changes nothing, so the same
        request can be repeated safely.

        ``name`` is not drafted: it changes when the request succeeds, as its last step. A field the request leaves out
        is neither changed nor checked, apart from a custom text kept beside a new design (see
        ``TemplateContentInput``).

        When the template changes in the dashboard or through another request while this one writes it, the request
        applies its fields again over the new draft. It answers 503 when that keeps happening; retry it.

        Args:
            account_id: Account ID
            template_id: Template ID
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
            Template updated. The Template object is the published copy; ``has_draft`` says whether a draft is left.

        Raises:
            ApiError: Invalid template_id, an invalid body or field, a request with no changes, or a publish with
                nothing to publish or a draft that cannot be rendered. The message names the field and the problem.
                Unauthorized Missing ``templates:write`` scope Template not found Request in progress. This response
                always includes ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use
                that header tuple, not the human-readable message, to distinguish this retryable idempotency state from
                other HTTP 409s. Idempotency key was already used with a different HTTP method, resolved request path,
                or request body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Too many
                requests Internal server error The template changed in the dashboard or through another request while
                this one was writing it, more often than the request retries by itself. Retry after ``Retry-After``
                seconds; on an operation that takes an ``Idempotency-Key``, retry with the same key. ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.update_template(
                account_id, template_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTemplatesWithRawResponse:
        return self._with_raw_response


class TemplatesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_template(
        self,
        account_id: UUID,
        body: CreateTemplateRequest | CreateTemplateRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Template, CreateTemplateErrorBody]:
        """Creates a transactional template. Its fields go to its draft, as a dashboard save does, so sends keep failing
        until it is published: pass ``publish: true`` to publish it in the same request, or call Publish Template.

        ``content.mjml`` makes an ``advanced`` template and ``content.html`` an ``html`` template. A template with
        neither must name its ``editor``. The editor never changes after create.

        MJML is compiled in strict mode, and HTML must use full ``https://`` URLs for its images and stylesheets: the
        API cannot upload files.

        A create with ``publish: true`` and nothing to publish is refused and creates nothing.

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
            url_template=self._server.default("/v2/accounts/{account_id}/templates"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateTemplateRequest | CreateTemplateRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Template],
            error_mapper=create_template_error_mapper,
            request_options=request_options,
        )

    def delete_template(
        self, account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteTemplateErrorBody]:
        """Deletes a transactional template, as the dashboard does. Sends of it fail from then on, and a second delete
        answers 404.

        Args:
            account_id: Account ID
            template_id: Template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/templates/{template_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("template_id", template_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SuccessResponse],
            error_mapper=delete_template_error_mapper,
            request_options=request_options,
        )

    def discard_template_draft(
        self, account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Template, DiscardTemplateDraftErrorBody]:
        """Discards a template's draft, the changes saved in the dashboard or through the API that are not published
        yet. A template with no draft is answered as it is, so the request can be repeated safely.

        Args:
            account_id: Account ID
            template_id: Template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/templates/{template_id}/draft"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("template_id", template_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Template],
            error_mapper=discard_template_draft_error_mapper,
            request_options=request_options,
        )

    def get_template(
        self, account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Template, GetTemplateErrorBody]:
        """Returns one of the account's transactional templates: its published copy, which is what a send uses, with its
        content and the variable list a send has to satisfy. ``has_draft`` says whether changes are waiting to be
        published; Get Template Draft returns them. A campaign design's ID is not addressable here and answers 404.

        Args:
            account_id: Account ID
            template_id: Template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/templates/{template_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("template_id", template_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Template],
            error_mapper=get_template_error_mapper,
            request_options=request_options,
        )

    def get_template_draft(
        self, account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[TemplateDraft, GetTemplateDraftErrorBody]:
        """Returns a template's draft: the changes saved in the dashboard or through the API that are not published yet.
        Sends use the published copy, which Get Template returns, until the draft is published.

        A template with no draft answers 404 ``template has no draft``; its ``has_draft`` is false.

        Args:
            account_id: Account ID
            template_id: Template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/templates/{template_id}/draft"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("template_id", template_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[TemplateDraft],
            error_mapper=get_template_draft_error_mapper,
            request_options=request_options,
        )

    def get_template_version(
        self,
        account_id: UUID,
        template_id: UUID,
        version_id: UUID,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TemplateVersionDetail, GetTemplateVersionErrorBody]:
        """Returns one published version of a template with its content.

        Args:
            account_id: Account ID
            template_id: Template ID
            version_id: Version ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/accounts/{account_id}/templates/{template_id}/versions/{version_id}"
            ),
            path_params=[
                param[UUID]("account_id", account_id),
                param[UUID]("template_id", template_id),
                param[UUID]("version_id", version_id),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[TemplateVersionDetail],
            error_mapper=get_template_version_error_mapper,
            request_options=request_options,
        )

    def list_template_versions(
        self, account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[TemplateVersionsResponse, ListTemplateVersionsErrorBody]:
        """Returns a template's published versions, newest first, without their content. Every publish of a draft makes
        a version. A template keeps its 50 most recent versions, so the list is not paginated. Get Template Version
        returns one version with its content.

        Args:
            account_id: Account ID
            template_id: Template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/templates/{template_id}/versions"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("template_id", template_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[TemplateVersionsResponse],
            error_mapper=list_template_versions_error_mapper,
            request_options=request_options,
        )

    def list_templates(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedTemplatesResponse, ListTemplatesErrorBody]:
        """Returns a cursor-paginated list of the account's transactional templates, newest first. Campaign designs are
        a different resource and never appear here. Each template is listed without its ``content``; Get Template
        returns it.

        A template with no design yet is listed like any other; whether it can be sent is the send's answer, not this
        one.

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
            url_template=self._server.default("/v2/accounts/{account_id}/templates"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[PaginatedTemplatesResponse],
            error_mapper=list_templates_error_mapper,
            request_options=request_options,
        )

    def publish_template(
        self,
        account_id: UUID,
        template_id: UUID,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Template, PublishTemplateErrorBody]:
        """Publishes a template's draft, so sends use it, and keeps it as a new version. The whole draft is published,
        including changes made in the dashboard. A template with no draft has nothing to publish and is answered as it
        is when its published copy has a body, so the request can be repeated safely.

        The operation takes no request body; one sent is ignored.

        Args:
            account_id: Account ID
            template_id: Template ID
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
            url_template=self._server.default("/v2/accounts/{account_id}/templates/{template_id}/publish"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("template_id", template_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Template],
            error_mapper=publish_template_error_mapper,
            request_options=request_options,
        )

    def restore_template_version(
        self,
        account_id: UUID,
        template_id: UUID,
        version_id: UUID,
        *,
        idempotency_key: str | None = None,
        body: RestoreTemplateVersionRequest | RestoreTemplateVersionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Template, RestoreTemplateVersionErrorBody]:
        """Restores a published version into the template's draft. With ``publish: true`` the draft is then published,
        as Publish Template does; a version the publish checks refuse is refused before the restore, and the draft is
        left as it was.

        Args:
            account_id: Account ID
            template_id: Template ID
            version_id: Version ID
            idempotency_key: Optional idempotency key for safe request retries. Must be a unique string for each logical
                request. An identical request with a completed stored outcome returns the original status and body. An
                in-progress execution returns 409, a changed method/path/body returns 422, and a released 5xx execution
                may run again. Keys for non-secret responses expire after 24 hours. API-key create responses include a
                one-time ``secret_key``, so successful encrypted replay responses for those operations expire after 5
                minutes.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/accounts/{account_id}/templates/{template_id}/versions/{version_id}/restore"
            ),
            path_params=[
                param[UUID]("account_id", account_id),
                param[UUID]("template_id", template_id),
                param[UUID]("version_id", version_id),
            ],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[RestoreTemplateVersionRequest | RestoreTemplateVersionRequestDict | None](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Template],
            error_mapper=restore_template_version_error_mapper,
            request_options=request_options,
        )

    def update_template(
        self,
        account_id: UUID,
        template_id: UUID,
        body: UpdateTemplateRequest | UpdateTemplateRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Template, UpdateTemplateErrorBody]:
        """Changes a transactional template. Every field but ``name`` goes to the template's draft, the same draft the
        dashboard edits, and sends use the published copy until the draft is published: pass ``publish: true``, or call
        Publish Template. A publish publishes the whole draft, including changes made in the dashboard. A draft that
        ends up equal to the published copy is not kept, and a request that changes nothing changes nothing, so the same
        request can be repeated safely.

        ``name`` is not drafted: it changes when the request succeeds, as its last step. A field the request leaves out
        is neither changed nor checked, apart from a custom text kept beside a new design (see
        ``TemplateContentInput``).

        When the template changes in the dashboard or through another request while this one writes it, the request
        applies its fields again over the new draft. It answers 503 when that keeps happening; retry it.

        Args:
            account_id: Account ID
            template_id: Template ID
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
            url_template=self._server.default("/v2/accounts/{account_id}/templates/{template_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("template_id", template_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[UpdateTemplateRequest | UpdateTemplateRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Template],
            error_mapper=update_template_error_mapper,
            request_options=request_options,
        )


class AsyncTemplatesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_template(
        self,
        account_id: UUID,
        body: CreateTemplateRequest | CreateTemplateRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Template, CreateTemplateErrorBody]:
        """Creates a transactional template. Its fields go to its draft, as a dashboard save does, so sends keep failing
        until it is published: pass ``publish: true`` to publish it in the same request, or call Publish Template.

        ``content.mjml`` makes an ``advanced`` template and ``content.html`` an ``html`` template. A template with
        neither must name its ``editor``. The editor never changes after create.

        MJML is compiled in strict mode, and HTML must use full ``https://`` URLs for its images and stylesheets: the
        API cannot upload files.

        A create with ``publish: true`` and nothing to publish is refused and creates nothing.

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
            url_template=self._server.default("/v2/accounts/{account_id}/templates"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateTemplateRequest | CreateTemplateRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Template],
            error_mapper=create_template_error_mapper,
            request_options=request_options,
        )

    async def delete_template(
        self, account_id: UUID, template_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteTemplateErrorBody]:
        """Deletes a transactional template, as the dashboard does. Sends of it fail from then on, and a second delete
        answers 404.

        Args:
            account_id: Account ID
            template_id: Template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/templates/{template_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("template_id", template_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SuccessResponse],
            error_mapper=delete_template_error_mapper,
            request_options=request_options,
        )

    async def discard_template_draft(
        self, account_id: UUID, template_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Template, DiscardTemplateDraftErrorBody]:
        """Discards a template's draft, the changes saved in the dashboard or through the API that are not published
        yet. A template with no draft is answered as it is, so the request can be repeated safely.

        Args:
            account_id: Account ID
            template_id: Template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/templates/{template_id}/draft"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("template_id", template_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Template],
            error_mapper=discard_template_draft_error_mapper,
            request_options=request_options,
        )

    async def get_template(
        self, account_id: UUID, template_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Template, GetTemplateErrorBody]:
        """Returns one of the account's transactional templates: its published copy, which is what a send uses, with its
        content and the variable list a send has to satisfy. ``has_draft`` says whether changes are waiting to be
        published; Get Template Draft returns them. A campaign design's ID is not addressable here and answers 404.

        Args:
            account_id: Account ID
            template_id: Template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/templates/{template_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("template_id", template_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Template],
            error_mapper=get_template_error_mapper,
            request_options=request_options,
        )

    async def get_template_draft(
        self, account_id: UUID, template_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[TemplateDraft, GetTemplateDraftErrorBody]:
        """Returns a template's draft: the changes saved in the dashboard or through the API that are not published yet.
        Sends use the published copy, which Get Template returns, until the draft is published.

        A template with no draft answers 404 ``template has no draft``; its ``has_draft`` is false.

        Args:
            account_id: Account ID
            template_id: Template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/templates/{template_id}/draft"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("template_id", template_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[TemplateDraft],
            error_mapper=get_template_draft_error_mapper,
            request_options=request_options,
        )

    async def get_template_version(
        self,
        account_id: UUID,
        template_id: UUID,
        version_id: UUID,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TemplateVersionDetail, GetTemplateVersionErrorBody]:
        """Returns one published version of a template with its content.

        Args:
            account_id: Account ID
            template_id: Template ID
            version_id: Version ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/accounts/{account_id}/templates/{template_id}/versions/{version_id}"
            ),
            path_params=[
                param[UUID]("account_id", account_id),
                param[UUID]("template_id", template_id),
                param[UUID]("version_id", version_id),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[TemplateVersionDetail],
            error_mapper=get_template_version_error_mapper,
            request_options=request_options,
        )

    async def list_template_versions(
        self, account_id: UUID, template_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[TemplateVersionsResponse, ListTemplateVersionsErrorBody]:
        """Returns a template's published versions, newest first, without their content. Every publish of a draft makes
        a version. A template keeps its 50 most recent versions, so the list is not paginated. Get Template Version
        returns one version with its content.

        Args:
            account_id: Account ID
            template_id: Template ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/templates/{template_id}/versions"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("template_id", template_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[TemplateVersionsResponse],
            error_mapper=list_template_versions_error_mapper,
            request_options=request_options,
        )

    async def list_templates(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedTemplatesResponse, ListTemplatesErrorBody]:
        """Returns a cursor-paginated list of the account's transactional templates, newest first. Campaign designs are
        a different resource and never appear here. Each template is listed without its ``content``; Get Template
        returns it.

        A template with no design yet is listed like any other; whether it can be sent is the send's answer, not this
        one.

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
            url_template=self._server.default("/v2/accounts/{account_id}/templates"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[PaginatedTemplatesResponse],
            error_mapper=list_templates_error_mapper,
            request_options=request_options,
        )

    async def publish_template(
        self,
        account_id: UUID,
        template_id: UUID,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Template, PublishTemplateErrorBody]:
        """Publishes a template's draft, so sends use it, and keeps it as a new version. The whole draft is published,
        including changes made in the dashboard. A template with no draft has nothing to publish and is answered as it
        is when its published copy has a body, so the request can be repeated safely.

        The operation takes no request body; one sent is ignored.

        Args:
            account_id: Account ID
            template_id: Template ID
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
            url_template=self._server.default("/v2/accounts/{account_id}/templates/{template_id}/publish"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("template_id", template_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Template],
            error_mapper=publish_template_error_mapper,
            request_options=request_options,
        )

    async def restore_template_version(
        self,
        account_id: UUID,
        template_id: UUID,
        version_id: UUID,
        *,
        idempotency_key: str | None = None,
        body: RestoreTemplateVersionRequest | RestoreTemplateVersionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Template, RestoreTemplateVersionErrorBody]:
        """Restores a published version into the template's draft. With ``publish: true`` the draft is then published,
        as Publish Template does; a version the publish checks refuse is refused before the restore, and the draft is
        left as it was.

        Args:
            account_id: Account ID
            template_id: Template ID
            version_id: Version ID
            idempotency_key: Optional idempotency key for safe request retries. Must be a unique string for each logical
                request. An identical request with a completed stored outcome returns the original status and body. An
                in-progress execution returns 409, a changed method/path/body returns 422, and a released 5xx execution
                may run again. Keys for non-secret responses expire after 24 hours. API-key create responses include a
                one-time ``secret_key``, so successful encrypted replay responses for those operations expire after 5
                minutes.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/accounts/{account_id}/templates/{template_id}/versions/{version_id}/restore"
            ),
            path_params=[
                param[UUID]("account_id", account_id),
                param[UUID]("template_id", template_id),
                param[UUID]("version_id", version_id),
            ],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[RestoreTemplateVersionRequest | RestoreTemplateVersionRequestDict | None](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Template],
            error_mapper=restore_template_version_error_mapper,
            request_options=request_options,
        )

    async def update_template(
        self,
        account_id: UUID,
        template_id: UUID,
        body: UpdateTemplateRequest | UpdateTemplateRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Template, UpdateTemplateErrorBody]:
        """Changes a transactional template. Every field but ``name`` goes to the template's draft, the same draft the
        dashboard edits, and sends use the published copy until the draft is published: pass ``publish: true``, or call
        Publish Template. A publish publishes the whole draft, including changes made in the dashboard. A draft that
        ends up equal to the published copy is not kept, and a request that changes nothing changes nothing, so the same
        request can be repeated safely.

        ``name`` is not drafted: it changes when the request succeeds, as its last step. A field the request leaves out
        is neither changed nor checked, apart from a custom text kept beside a new design (see
        ``TemplateContentInput``).

        When the template changes in the dashboard or through another request while this one writes it, the request
        applies its fields again over the new draft. It answers 503 when that keeps happening; retry it.

        Args:
            account_id: Account ID
            template_id: Template ID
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
            url_template=self._server.default("/v2/accounts/{account_id}/templates/{template_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("template_id", template_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[UpdateTemplateRequest | UpdateTemplateRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Template],
            error_mapper=update_template_error_mapper,
            request_options=request_options,
        )
