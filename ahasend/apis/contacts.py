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
from ..errors.batch_upsert_contacts_error import BatchUpsertContactsErrorBody, batch_upsert_contacts_error_mapper
from ..errors.create_contact_error import CreateContactErrorBody, create_contact_error_mapper
from ..errors.delete_contact_error import DeleteContactErrorBody, delete_contact_error_mapper
from ..errors.get_contact_error import GetContactErrorBody, get_contact_error_mapper
from ..errors.get_contacts_error import GetContactsErrorBody, get_contacts_error_mapper
from ..errors.update_contact_error import UpdateContactErrorBody, update_contact_error_mapper
from ..models.batch_upsert_contacts_request import BatchUpsertContactsRequest, BatchUpsertContactsRequestDict
from ..models.batch_upsert_contacts_response import BatchUpsertContactsResponse
from ..models.contact import Contact
from ..models.create_contact_request import CreateContactRequest, CreateContactRequestDict
from ..models.enums.status import StatusOrStr
from ..models.paginated_contacts_response import PaginatedContactsResponse
from ..models.success_response import SuccessResponse
from ..models.update_contact_request import UpdateContactRequest, UpdateContactRequestDict
from ..server.server import Server


class Contacts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ContactsWithRawResponse(client, server, auth)

    def batch_upsert_contacts(
        self,
        account_id: UUID,
        body: BatchUpsertContactsRequest | BatchUpsertContactsRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchUpsertContactsResponse:
        """Synchronously creates or updates one through 1,000 account-global contacts. Duplicate normalized emails all
        fail without application; deterministic record failures do not block valid records. Successful effects and the
        optional idempotency replay response commit atomically and use the ordinary 24-hour replay window. Malformed,
        empty, and over-cap request 400s are also deterministic and replayable. Reusing a key with a different method,
        resolved path, or semantic JSON payload returns 422. An identical keyed request replays the same status and a
        semantically equivalent JSON response.

        Measured pacing guidance: batch size is a cap, not a throughput target. Measure end-to-end latency with
        representative data, submit the next synchronous batch only after the previous response, and reduce batch size
        or pace requests when latency grows. Honor 429 responses before continuing; the API makes no fixed throughput
        guarantee.

        Args:
            account_id: Value sent with the request.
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
            Ordered per-contact outcomes

        Raises:
            ApiError: Malformed, empty, or over-cap request. An identical keyed retry replays the stored response with
                ``Idempotent-Replayed: true``. Unauthorized Missing ``contacts:write`` scope An idempotency-key
                execution is already in progress Idempotency key was already used with a different HTTP method, resolved
                request path, or request body. This response includes neither ``Idempotent-Replayed`` nor
                ``Retry-After``. Too many requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.batch_upsert_contacts(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def create_contact(
        self,
        account_id: UUID,
        body: CreateContactRequest | CreateContactRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Contact:
        """Creates one account-global contact with no list membership. Email is trimmed and lowercased. Writable
        attributes must match the account's dashboard-managed definitions; validation, membership, and activity fields
        are response-only. The contact cannot be campaign-targeted until it is added to a list with the Lists endpoints.
        This operation does not read or change suppression records.

        The optional ``Idempotency-Key`` follows the ordinary 24-hour v2 replay contract. Successful 201,
        controller-produced deterministic 400, and duplicate contact 409 outcomes are stored for 24 hours. An identical
        request replays the same status and semantically equivalent JSON body with ``Idempotent-Replayed: true``.
        Authentication, authorization, rate-limit, payload-mismatch, and server-error responses are not stored. Reusing
        the key with a different method, resolved path, or semantic JSON payload returns 422.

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
            Contact created successfully

        Raises:
            ApiError: Invalid request body, email, or attribute value Unauthorized Missing ``contacts:write`` scope
                Either the normalized email already exists on the account or the idempotency-key execution is in
                progress. The in-progress case is identified only by ``Idempotent-Replayed: false`` plus a positive
                integer ``Retry-After``. A fresh duplicate-contact response has neither header; a stored replay of that
                response has ``Idempotent-Replayed: true``. Idempotency key was already used with a different HTTP
                method, resolved request path, or request body. This response includes neither ``Idempotent-Replayed``
                nor ``Retry-After``. Too many requests Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_contact(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def delete_contact(
        self, account_id: UUID, id_or_email: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Permanently deletes one account-scoped contact. UUID-shaped path values resolve by ID; all other values
        resolve by trimmed, lowercased email; email identifiers must be percent-encoded exactly once as URL path
        segments.

        This is destructive history removal. Running and paused workflow instances and their active jobs are cancelled,
        while the cancelled workflow rows and events remain for audit. The contact and its unsubscribe record, list
        memberships, campaign-recipient records, opens, and clicks are permanently removed by cascades. Complaint,
        permanent, and protected suppressions remain byte-for-byte unchanged. Prefer unsubscribe over delete when the
        intent is only to prevent marketing delivery.

        Args:
            account_id: Account ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Contact deleted

        Raises:
            ApiError: Unauthorized Missing ``contacts:delete`` scope Contact not found Too many requests Internal server
                error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.delete_contact(account_id, id_or_email, request_options=request_options))

    def get_contact(
        self, account_id: UUID, id_or_email: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Contact:
        """Returns one account-scoped contact. UUID-shaped values resolve by ID; all other values resolve by trimmed,
        lowercased email. Email identifiers must be percent-encoded exactly once as URL path segments; pass a raw email
        to SDKs, including addresses such as ``user+tag@example.com``.

        Args:
            account_id: Account ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Contact

        Raises:
            ApiError: Unauthorized Missing ``contacts:read`` scope Contact not found Too many requests Internal server
                error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_contact(account_id, id_or_email, request_options=request_options))

    def get_contacts(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        email: EmailStr | None = None,
        status: StatusOrStr | None = None,
        subscribed: bool | None = None,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PaginatedContactsResponse:
        """Returns account-global contacts in newest-first ``(created_at, id)`` order. ``after`` and ``before`` are
        mutually exclusive. Attribute values are recursive legacy JSON; they are intentionally broader than canonical
        values accepted by contact writes.

        Args:
            account_id: Account ID
            limit: Maximum number of contacts to return
            after: Cursor for the next page; cannot be combined with ``before``
            before: Cursor for the previous page; cannot be combined with ``after``
            email: Normalized exact email filter
            status: Contact status filter
            subscribed: Filter by global subscription state
            from_time: Include contacts created at or after this RFC3339 time
            to_time: Include contacts created at or before this RFC3339 time
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated contacts

        Raises:
            ApiError: Invalid filter or cursor Unauthorized Missing ``contacts:read`` scope Too many requests Internal
                server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_contacts(
                account_id,
                limit=limit,
                after=after,
                before=before,
                email=email,
                status=status,
                subscribed=subscribed,
                from_time=from_time,
                to_time=to_time,
                request_options=request_options,
            ),
        )

    def update_contact(
        self,
        account_id: UUID,
        id_or_email: str,
        body: UpdateContactRequest | UpdateContactRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Contact:
        """Partially updates one account-scoped contact. UUID-shaped path values resolve by ID; all other values resolve
        by trimmed, lowercased email. Email identifiers must be percent-encoded exactly once as URL path segments. A
        null attribute member deletes that key; the other writable values remain canonical and dashboard-definition
        driven. Subscription changes are independent of suppression records.

        Args:
            account_id: Account ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated contact

        Raises:
            ApiError: Invalid request body, replacement email, or attribute Unauthorized Missing ``contacts:write``
                scope Contact not found Replacement email conflicts with another contact Too many requests Internal
                server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.update_contact(account_id, id_or_email, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ContactsWithRawResponse:
        return self._with_raw_response


class AsyncContacts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncContactsWithRawResponse(client, server, auth)

    async def batch_upsert_contacts(
        self,
        account_id: UUID,
        body: BatchUpsertContactsRequest | BatchUpsertContactsRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchUpsertContactsResponse:
        """Synchronously creates or updates one through 1,000 account-global contacts. Duplicate normalized emails all
        fail without application; deterministic record failures do not block valid records. Successful effects and the
        optional idempotency replay response commit atomically and use the ordinary 24-hour replay window. Malformed,
        empty, and over-cap request 400s are also deterministic and replayable. Reusing a key with a different method,
        resolved path, or semantic JSON payload returns 422. An identical keyed request replays the same status and a
        semantically equivalent JSON response.

        Measured pacing guidance: batch size is a cap, not a throughput target. Measure end-to-end latency with
        representative data, submit the next synchronous batch only after the previous response, and reduce batch size
        or pace requests when latency grows. Honor 429 responses before continuing; the API makes no fixed throughput
        guarantee.

        Args:
            account_id: Value sent with the request.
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
            Ordered per-contact outcomes

        Raises:
            ApiError: Malformed, empty, or over-cap request. An identical keyed retry replays the stored response with
                ``Idempotent-Replayed: true``. Unauthorized Missing ``contacts:write`` scope An idempotency-key
                execution is already in progress Idempotency key was already used with a different HTTP method, resolved
                request path, or request body. This response includes neither ``Idempotent-Replayed`` nor
                ``Retry-After``. Too many requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_upsert_contacts(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def create_contact(
        self,
        account_id: UUID,
        body: CreateContactRequest | CreateContactRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Contact:
        """Creates one account-global contact with no list membership. Email is trimmed and lowercased. Writable
        attributes must match the account's dashboard-managed definitions; validation, membership, and activity fields
        are response-only. The contact cannot be campaign-targeted until it is added to a list with the Lists endpoints.
        This operation does not read or change suppression records.

        The optional ``Idempotency-Key`` follows the ordinary 24-hour v2 replay contract. Successful 201,
        controller-produced deterministic 400, and duplicate contact 409 outcomes are stored for 24 hours. An identical
        request replays the same status and semantically equivalent JSON body with ``Idempotent-Replayed: true``.
        Authentication, authorization, rate-limit, payload-mismatch, and server-error responses are not stored. Reusing
        the key with a different method, resolved path, or semantic JSON payload returns 422.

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
            Contact created successfully

        Raises:
            ApiError: Invalid request body, email, or attribute value Unauthorized Missing ``contacts:write`` scope
                Either the normalized email already exists on the account or the idempotency-key execution is in
                progress. The in-progress case is identified only by ``Idempotent-Replayed: false`` plus a positive
                integer ``Retry-After``. A fresh duplicate-contact response has neither header; a stored replay of that
                response has ``Idempotent-Replayed: true``. Idempotency key was already used with a different HTTP
                method, resolved request path, or request body. This response includes neither ``Idempotent-Replayed``
                nor ``Retry-After``. Too many requests Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_contact(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def delete_contact(
        self, account_id: UUID, id_or_email: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Permanently deletes one account-scoped contact. UUID-shaped path values resolve by ID; all other values
        resolve by trimmed, lowercased email; email identifiers must be percent-encoded exactly once as URL path
        segments.

        This is destructive history removal. Running and paused workflow instances and their active jobs are cancelled,
        while the cancelled workflow rows and events remain for audit. The contact and its unsubscribe record, list
        memberships, campaign-recipient records, opens, and clicks are permanently removed by cascades. Complaint,
        permanent, and protected suppressions remain byte-for-byte unchanged. Prefer unsubscribe over delete when the
        intent is only to prevent marketing delivery.

        Args:
            account_id: Account ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Contact deleted

        Raises:
            ApiError: Unauthorized Missing ``contacts:delete`` scope Contact not found Too many requests Internal server
                error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_contact(account_id, id_or_email, request_options=request_options)
        )

    async def get_contact(
        self, account_id: UUID, id_or_email: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Contact:
        """Returns one account-scoped contact. UUID-shaped values resolve by ID; all other values resolve by trimmed,
        lowercased email. Email identifiers must be percent-encoded exactly once as URL path segments; pass a raw email
        to SDKs, including addresses such as ``user+tag@example.com``.

        Args:
            account_id: Account ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Contact

        Raises:
            ApiError: Unauthorized Missing ``contacts:read`` scope Contact not found Too many requests Internal server
                error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_contact(account_id, id_or_email, request_options=request_options)
        )

    async def get_contacts(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        email: EmailStr | None = None,
        status: StatusOrStr | None = None,
        subscribed: bool | None = None,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PaginatedContactsResponse:
        """Returns account-global contacts in newest-first ``(created_at, id)`` order. ``after`` and ``before`` are
        mutually exclusive. Attribute values are recursive legacy JSON; they are intentionally broader than canonical
        values accepted by contact writes.

        Args:
            account_id: Account ID
            limit: Maximum number of contacts to return
            after: Cursor for the next page; cannot be combined with ``before``
            before: Cursor for the previous page; cannot be combined with ``after``
            email: Normalized exact email filter
            status: Contact status filter
            subscribed: Filter by global subscription state
            from_time: Include contacts created at or after this RFC3339 time
            to_time: Include contacts created at or before this RFC3339 time
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated contacts

        Raises:
            ApiError: Invalid filter or cursor Unauthorized Missing ``contacts:read`` scope Too many requests Internal
                server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_contacts(
                account_id,
                limit=limit,
                after=after,
                before=before,
                email=email,
                status=status,
                subscribed=subscribed,
                from_time=from_time,
                to_time=to_time,
                request_options=request_options,
            ),
        )

    async def update_contact(
        self,
        account_id: UUID,
        id_or_email: str,
        body: UpdateContactRequest | UpdateContactRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Contact:
        """Partially updates one account-scoped contact. UUID-shaped path values resolve by ID; all other values resolve
        by trimmed, lowercased email. Email identifiers must be percent-encoded exactly once as URL path segments. A
        null attribute member deletes that key; the other writable values remain canonical and dashboard-definition
        driven. Subscription changes are independent of suppression records.

        Args:
            account_id: Account ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated contact

        Raises:
            ApiError: Invalid request body, replacement email, or attribute Unauthorized Missing ``contacts:write``
                scope Contact not found Replacement email conflicts with another contact Too many requests Internal
                server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.update_contact(account_id, id_or_email, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncContactsWithRawResponse:
        return self._with_raw_response


class ContactsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_upsert_contacts(
        self,
        account_id: UUID,
        body: BatchUpsertContactsRequest | BatchUpsertContactsRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchUpsertContactsResponse, BatchUpsertContactsErrorBody]:
        """Synchronously creates or updates one through 1,000 account-global contacts. Duplicate normalized emails all
        fail without application; deterministic record failures do not block valid records. Successful effects and the
        optional idempotency replay response commit atomically and use the ordinary 24-hour replay window. Malformed,
        empty, and over-cap request 400s are also deterministic and replayable. Reusing a key with a different method,
        resolved path, or semantic JSON payload returns 422. An identical keyed request replays the same status and a
        semantically equivalent JSON response.

        Measured pacing guidance: batch size is a cap, not a throughput target. Measure end-to-end latency with
        representative data, submit the next synchronous batch only after the previous response, and reduce batch size
        or pace requests when latency grows. Honor 429 responses before continuing; the API makes no fixed throughput
        guarantee.

        Args:
            account_id: Value sent with the request.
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
            url_template=self._server.default("/v2/accounts/{account_id}/contacts/batch"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[BatchUpsertContactsRequest | BatchUpsertContactsRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[BatchUpsertContactsResponse],
            error_mapper=batch_upsert_contacts_error_mapper,
            request_options=request_options,
        )

    def create_contact(
        self,
        account_id: UUID,
        body: CreateContactRequest | CreateContactRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Contact, CreateContactErrorBody]:
        """Creates one account-global contact with no list membership. Email is trimmed and lowercased. Writable
        attributes must match the account's dashboard-managed definitions; validation, membership, and activity fields
        are response-only. The contact cannot be campaign-targeted until it is added to a list with the Lists endpoints.
        This operation does not read or change suppression records.

        The optional ``Idempotency-Key`` follows the ordinary 24-hour v2 replay contract. Successful 201,
        controller-produced deterministic 400, and duplicate contact 409 outcomes are stored for 24 hours. An identical
        request replays the same status and semantically equivalent JSON body with ``Idempotent-Replayed: true``.
        Authentication, authorization, rate-limit, payload-mismatch, and server-error responses are not stored. Reusing
        the key with a different method, resolved path, or semantic JSON payload returns 422.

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
            url_template=self._server.default("/v2/accounts/{account_id}/contacts"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateContactRequest | CreateContactRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Contact],
            error_mapper=create_contact_error_mapper,
            request_options=request_options,
        )

    def delete_contact(
        self, account_id: UUID, id_or_email: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteContactErrorBody]:
        """Permanently deletes one account-scoped contact. UUID-shaped path values resolve by ID; all other values
        resolve by trimmed, lowercased email; email identifiers must be percent-encoded exactly once as URL path
        segments.

        This is destructive history removal. Running and paused workflow instances and their active jobs are cancelled,
        while the cancelled workflow rows and events remain for audit. The contact and its unsubscribe record, list
        memberships, campaign-recipient records, opens, and clicks are permanently removed by cascades. Complaint,
        permanent, and protected suppressions remain byte-for-byte unchanged. Prefer unsubscribe over delete when the
        intent is only to prevent marketing delivery.

        Args:
            account_id: Account ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/contacts/{id_or_email}"),
            path_params=[param[UUID]("account_id", account_id), param[str]("id_or_email", id_or_email)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SuccessResponse],
            error_mapper=delete_contact_error_mapper,
            request_options=request_options,
        )

    def get_contact(
        self, account_id: UUID, id_or_email: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Contact, GetContactErrorBody]:
        """Returns one account-scoped contact. UUID-shaped values resolve by ID; all other values resolve by trimmed,
        lowercased email. Email identifiers must be percent-encoded exactly once as URL path segments; pass a raw email
        to SDKs, including addresses such as ``user+tag@example.com``.

        Args:
            account_id: Account ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/contacts/{id_or_email}"),
            path_params=[param[UUID]("account_id", account_id), param[str]("id_or_email", id_or_email)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Contact],
            error_mapper=get_contact_error_mapper,
            request_options=request_options,
        )

    def get_contacts(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        email: EmailStr | None = None,
        status: StatusOrStr | None = None,
        subscribed: bool | None = None,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedContactsResponse, GetContactsErrorBody]:
        """Returns account-global contacts in newest-first ``(created_at, id)`` order. ``after`` and ``before`` are
        mutually exclusive. Attribute values are recursive legacy JSON; they are intentionally broader than canonical
        values accepted by contact writes.

        Args:
            account_id: Account ID
            limit: Maximum number of contacts to return
            after: Cursor for the next page; cannot be combined with ``before``
            before: Cursor for the previous page; cannot be combined with ``after``
            email: Normalized exact email filter
            status: Contact status filter
            subscribed: Filter by global subscription state
            from_time: Include contacts created at or after this RFC3339 time
            to_time: Include contacts created at or before this RFC3339 time
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/contacts"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
                param[EmailStr | None]("email", email),
                param[StatusOrStr | None]("status", status),
                param[bool | None]("subscribed", subscribed),
                param[RFC3339DateTime | None]("from_time", from_time),
                param[RFC3339DateTime | None]("to_time", to_time),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[PaginatedContactsResponse],
            error_mapper=get_contacts_error_mapper,
            request_options=request_options,
        )

    def update_contact(
        self,
        account_id: UUID,
        id_or_email: str,
        body: UpdateContactRequest | UpdateContactRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Contact, UpdateContactErrorBody]:
        """Partially updates one account-scoped contact. UUID-shaped path values resolve by ID; all other values resolve
        by trimmed, lowercased email. Email identifiers must be percent-encoded exactly once as URL path segments. A
        null attribute member deletes that key; the other writable values remain canonical and dashboard-definition
        driven. Subscription changes are independent of suppression records.

        Args:
            account_id: Account ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/accounts/{account_id}/contacts/{id_or_email}"),
            path_params=[param[UUID]("account_id", account_id), param[str]("id_or_email", id_or_email)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateContactRequest | UpdateContactRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Contact],
            error_mapper=update_contact_error_mapper,
            request_options=request_options,
        )


class AsyncContactsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_upsert_contacts(
        self,
        account_id: UUID,
        body: BatchUpsertContactsRequest | BatchUpsertContactsRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchUpsertContactsResponse, BatchUpsertContactsErrorBody]:
        """Synchronously creates or updates one through 1,000 account-global contacts. Duplicate normalized emails all
        fail without application; deterministic record failures do not block valid records. Successful effects and the
        optional idempotency replay response commit atomically and use the ordinary 24-hour replay window. Malformed,
        empty, and over-cap request 400s are also deterministic and replayable. Reusing a key with a different method,
        resolved path, or semantic JSON payload returns 422. An identical keyed request replays the same status and a
        semantically equivalent JSON response.

        Measured pacing guidance: batch size is a cap, not a throughput target. Measure end-to-end latency with
        representative data, submit the next synchronous batch only after the previous response, and reduce batch size
        or pace requests when latency grows. Honor 429 responses before continuing; the API makes no fixed throughput
        guarantee.

        Args:
            account_id: Value sent with the request.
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
            url_template=self._server.default("/v2/accounts/{account_id}/contacts/batch"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[BatchUpsertContactsRequest | BatchUpsertContactsRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[BatchUpsertContactsResponse],
            error_mapper=batch_upsert_contacts_error_mapper,
            request_options=request_options,
        )

    async def create_contact(
        self,
        account_id: UUID,
        body: CreateContactRequest | CreateContactRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Contact, CreateContactErrorBody]:
        """Creates one account-global contact with no list membership. Email is trimmed and lowercased. Writable
        attributes must match the account's dashboard-managed definitions; validation, membership, and activity fields
        are response-only. The contact cannot be campaign-targeted until it is added to a list with the Lists endpoints.
        This operation does not read or change suppression records.

        The optional ``Idempotency-Key`` follows the ordinary 24-hour v2 replay contract. Successful 201,
        controller-produced deterministic 400, and duplicate contact 409 outcomes are stored for 24 hours. An identical
        request replays the same status and semantically equivalent JSON body with ``Idempotent-Replayed: true``.
        Authentication, authorization, rate-limit, payload-mismatch, and server-error responses are not stored. Reusing
        the key with a different method, resolved path, or semantic JSON payload returns 422.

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
            url_template=self._server.default("/v2/accounts/{account_id}/contacts"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateContactRequest | CreateContactRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Contact],
            error_mapper=create_contact_error_mapper,
            request_options=request_options,
        )

    async def delete_contact(
        self, account_id: UUID, id_or_email: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteContactErrorBody]:
        """Permanently deletes one account-scoped contact. UUID-shaped path values resolve by ID; all other values
        resolve by trimmed, lowercased email; email identifiers must be percent-encoded exactly once as URL path
        segments.

        This is destructive history removal. Running and paused workflow instances and their active jobs are cancelled,
        while the cancelled workflow rows and events remain for audit. The contact and its unsubscribe record, list
        memberships, campaign-recipient records, opens, and clicks are permanently removed by cascades. Complaint,
        permanent, and protected suppressions remain byte-for-byte unchanged. Prefer unsubscribe over delete when the
        intent is only to prevent marketing delivery.

        Args:
            account_id: Account ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/contacts/{id_or_email}"),
            path_params=[param[UUID]("account_id", account_id), param[str]("id_or_email", id_or_email)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SuccessResponse],
            error_mapper=delete_contact_error_mapper,
            request_options=request_options,
        )

    async def get_contact(
        self, account_id: UUID, id_or_email: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Contact, GetContactErrorBody]:
        """Returns one account-scoped contact. UUID-shaped values resolve by ID; all other values resolve by trimmed,
        lowercased email. Email identifiers must be percent-encoded exactly once as URL path segments; pass a raw email
        to SDKs, including addresses such as ``user+tag@example.com``.

        Args:
            account_id: Account ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/contacts/{id_or_email}"),
            path_params=[param[UUID]("account_id", account_id), param[str]("id_or_email", id_or_email)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Contact],
            error_mapper=get_contact_error_mapper,
            request_options=request_options,
        )

    async def get_contacts(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        email: EmailStr | None = None,
        status: StatusOrStr | None = None,
        subscribed: bool | None = None,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedContactsResponse, GetContactsErrorBody]:
        """Returns account-global contacts in newest-first ``(created_at, id)`` order. ``after`` and ``before`` are
        mutually exclusive. Attribute values are recursive legacy JSON; they are intentionally broader than canonical
        values accepted by contact writes.

        Args:
            account_id: Account ID
            limit: Maximum number of contacts to return
            after: Cursor for the next page; cannot be combined with ``before``
            before: Cursor for the previous page; cannot be combined with ``after``
            email: Normalized exact email filter
            status: Contact status filter
            subscribed: Filter by global subscription state
            from_time: Include contacts created at or after this RFC3339 time
            to_time: Include contacts created at or before this RFC3339 time
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/contacts"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
                param[EmailStr | None]("email", email),
                param[StatusOrStr | None]("status", status),
                param[bool | None]("subscribed", subscribed),
                param[RFC3339DateTime | None]("from_time", from_time),
                param[RFC3339DateTime | None]("to_time", to_time),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[PaginatedContactsResponse],
            error_mapper=get_contacts_error_mapper,
            request_options=request_options,
        )

    async def update_contact(
        self,
        account_id: UUID,
        id_or_email: str,
        body: UpdateContactRequest | UpdateContactRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Contact, UpdateContactErrorBody]:
        """Partially updates one account-scoped contact. UUID-shaped path values resolve by ID; all other values resolve
        by trimmed, lowercased email. Email identifiers must be percent-encoded exactly once as URL path segments. A
        null attribute member deletes that key; the other writable values remain canonical and dashboard-definition
        driven. Subscription changes are independent of suppression records.

        Args:
            account_id: Account ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/accounts/{account_id}/contacts/{id_or_email}"),
            path_params=[param[UUID]("account_id", account_id), param[str]("id_or_email", id_or_email)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateContactRequest | UpdateContactRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Contact],
            error_mapper=update_contact_error_mapper,
            request_options=request_options,
        )
