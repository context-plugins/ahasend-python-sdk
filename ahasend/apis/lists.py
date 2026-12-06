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
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.batch_add_list_contacts_error import BatchAddListContactsErrorBody, batch_add_list_contacts_error_mapper
from ..errors.create_list_error import CreateListErrorBody, create_list_error_mapper
from ..errors.delete_list_contact_error import DeleteListContactErrorBody, delete_list_contact_error_mapper
from ..errors.delete_list_error import DeleteListErrorBody, delete_list_error_mapper
from ..errors.get_contact_lists_error import GetContactListsErrorBody, get_contact_lists_error_mapper
from ..errors.get_list_contacts_error import GetListContactsErrorBody, get_list_contacts_error_mapper
from ..errors.get_list_error import GetListErrorBody, get_list_error_mapper
from ..errors.get_lists_error import GetListsErrorBody, get_lists_error_mapper
from ..errors.update_list_error import UpdateListErrorBody, update_list_error_mapper
from ..errors.upsert_list_contact_error import UpsertListContactErrorBody, upsert_list_contact_error_mapper
from ..models.batch_add_list_contacts_request import BatchAddListContactsRequest, BatchAddListContactsRequestDict
from ..models.batch_add_list_contacts_response import BatchAddListContactsResponse
from ..models.contact_list import ContactList
from ..models.create_contact_list_request import CreateContactListRequest, CreateContactListRequestDict
from ..models.enums.subscription_status_variant_ivzoyb import SubscriptionStatusVariantIvzoybOrStr
from ..models.list_contact import ListContact
from ..models.paginated_contact_lists_response import PaginatedContactListsResponse
from ..models.paginated_list_contacts_response import PaginatedListContactsResponse
from ..models.success_response import SuccessResponse
from ..models.update_contact_list_request import UpdateContactListRequest, UpdateContactListRequestDict
from ..models.upsert_list_contact_request import UpsertListContactRequest, UpsertListContactRequestDict
from ..server.server import Server


class Lists:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListsWithRawResponse(client, server, auth)

    def batch_add_list_contacts(
        self,
        account_id: UUID,
        list_id: UUID,
        body: BatchAddListContactsRequest | BatchAddListContactsRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchAddListContactsResponse:
        """Synchronously adds one through 1,000 existing contacts to one list. This operation only ever inserts: an
        entry whose membership already exists is reported ``already_member`` and the stored row is left exactly as it
        stands, whatever its status, so bulk work can never erase an unsubscribe. A membership it creates is
        ``confirmed``. No contact is created, and an entry naming nobody in this account is reported ``not_found``.

        One malformed entry does not cost the others their result. An entry is reported ``invalid`` when it is not an
        object, names neither or both of ``email`` and ``id``, carries any other property, holds an ``id`` that is not a
        string or not a UUID, or an ``email`` that is not a string or fails the validation contact writes apply, or
        repeats an identifier another entry already used. Duplicates are counted on the normalized identifier, so
        ``A@x.com`` and ``a@x.com`` are one identifier and both entries fail. A contact named twice by different kinds
        of identifier is settled by payload order: the earliest position that would create the membership takes
        ``added``, and every later one takes ``already_member``. An unknown property beside ``data`` is still a 400 for
        the whole request.

        The memberships and the optional idempotency replay response commit atomically and use the ordinary 24-hour
        replay window. Every status this operation's handler produces is stored and replayable: the 200, the 404 for a
        list that is not there, and each of the 400s below. Reusing a key with a different method, resolved path, or
        semantic JSON payload returns 422. An identical keyed request replays the same status and a semantically
        equivalent JSON response.

        Measured pacing guidance: batch size is a cap, not a throughput target. Measure end-to-end latency with
        representative data, submit the next synchronous batch only after the previous response, and reduce batch size
        or pace requests when latency grows. Honor 429 responses before continuing; the API makes no fixed throughput
        guarantee.

        Args:
            account_id: Account ID
            list_id: List ID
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
            Ordered per-entry outcomes

        Raises:
            ApiError: A malformed ``list_id``, a body that is not a single JSON object, an unknown property beside
                ``data``, a ``data`` that is absent, null or not an array, an empty ``data`` array, or more than 1,000
                entries. An identical keyed retry replays the stored response with ``Idempotent-Replayed: true``.
                Unauthorized Missing ``lists:write`` scope List not found. The handler produces this status, so it is
                stored against the idempotency key: an identical keyed retry replays it with ``Idempotent-Replayed:
                true`` rather than looking the list up again. Request in progress. This response always includes
                ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use that header
                tuple, not the human-readable message, to distinguish this retryable idempotency state from other HTTP
                409s. Idempotency key was already used with a different HTTP method, resolved request path, or request
                body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Too many requests
                Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.batch_add_list_contacts(
                account_id, list_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def create_list(
        self,
        account_id: UUID,
        body: CreateContactListRequest | CreateContactListRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ContactList:
        """Creates one list. Lists are static, private, and single opt-in, and names are not unique within an account. A
        new list has no members, so its ``contact_count`` is 0.

        The optional ``Idempotency-Key`` follows the ordinary 24-hour v2 replay contract. An identical request replays
        the same status and semantically equivalent JSON body with ``Idempotent-Replayed: true``. Reusing the key with a
        different method, resolved path, or semantic JSON payload returns 422.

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
            List created successfully

        Raises:
            ApiError: Invalid request body, or a property that is not writable. An identical keyed retry replays the
                stored response with ``Idempotent-Replayed: true``. Unauthorized Missing ``lists:write`` scope Request
                in progress. This response always includes ``Idempotent-Replayed: false`` and a positive integer
                ``Retry-After``. Clients must use that header tuple, not the human-readable message, to distinguish this
                retryable idempotency state from other HTTP 409s. Idempotency key was already used with a different HTTP
                method, resolved request path, or request body. This response includes neither ``Idempotent-Replayed``
                nor ``Retry-After``. Too many requests Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_list(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def delete_list(
        self, account_id: UUID, list_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Soft-deletes one account-scoped list. The list stops being readable and stops contributing recipients to any
        campaign, but every membership row is kept, so deleting a list never discards the record that someone
        unsubscribed from it or reported it as spam. Those memberships stop being readable with the list: this list
        answers 404 afterwards, and it no longer appears among a contact's lists.

        Deleting a list that is already gone returns 404, so a client retrying to convergence converges.

        Args:
            account_id: Account ID
            list_id: List ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List deleted

        Raises:
            ApiError: Malformed ``list_id`` Unauthorized Missing ``lists:delete`` scope List not found A campaign that
                still needs this list references it. Campaigns in ``draft``, ``validating``, ``scheduled``, ``sending``,
                ``paused``, or ``waiting_for_review`` block the delete, while ``sent``, ``failed``, and ``canceled``
                campaigns do not. This conflict carries no idempotency headers. Too many requests Internal server error
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.delete_list(account_id, list_id, request_options=request_options))

    def delete_list_contact(
        self, account_id: UUID, list_id: UUID, id_or_email: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Removes one contact from one list. UUID-shaped path values resolve by ID; all other values resolve by
        trimmed, lowercased email. Email identifiers must be percent-encoded exactly once as URL path segments; pass a
        raw email to SDKs, including addresses such as ``user+tag@example.com``.

        This deletes the membership row, and with it any record that the contact unsubscribed from this list, so
        re-adding them later is silent. Prefer unsubscribe over delete when the intent is only to prevent marketing
        delivery: ``PUT`` the same path with ``{"subscription_status": "unsubscribed"}`` instead, which is reversible
        and keeps the record. A ``complained`` membership, one whose contact reported the list as spam, cannot be
        removed and returns 409, so the contact cannot be added back as ``confirmed``. Removing a membership that is not
        there returns 404.

        Args:
            account_id: Account ID
            list_id: List ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Contact removed from the list

        Raises:
            ApiError: Malformed ``list_id`` Unauthorized Missing ``lists:write`` scope The list does not exist on this
                account, no contact matches ``{id_or_email}``, or the contact is not on this list. The message says
                which. The contact reported this list as spam; the membership is kept Too many requests Internal server
                error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.delete_list_contact(
                account_id, list_id, id_or_email, request_options=request_options
            ),
        )

    def get_contact_lists(
        self,
        account_id: UUID,
        id_or_email: str,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        subscription_status: SubscriptionStatusVariantIvzoybOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PaginatedListContactsResponse:
        """Returns the lists one contact is on, newest first on the membership's own ``(created_at, id)``. Each item
        carries the membership with the list embedded, and soft-deleted lists are excluded. This is the reverse of ``GET
        /v2/accounts/{account_id}/lists/{list_id}/contacts``, and the only way to answer what one person is subscribed
        to without walking every list. ``after`` and ``before`` are mutually exclusive.

        UUID-shaped path values resolve by ID; all other values resolve by trimmed, lowercased email. Email identifiers
        must be percent-encoded exactly once as URL path segments; pass a raw email to SDKs, including addresses such as
        ``user+tag@example.com``.

        To stop marketing mail to someone everywhere at once, `PUT /v2/accounts/{account_id}/contacts/{id_or_email}`
        with ``{"unsubscribed": true}``; there is no remove-from-all-lists operation. That is an account-wide verdict
        campaigns honour, and it does not change any membership here: every row still reads back with the status it
        holds, though the contact no longer counts toward any list's ``contact_count``. To record the decision on one
        list, ``PUT`` that membership with ``{"subscription_status": "unsubscribed"}``.

        Args:
            account_id: Account ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            limit: Maximum number of memberships to return
            after: Cursor for the next page; cannot be combined with ``before``
            before: Cursor for the previous page; cannot be combined with ``after``
            subscription_status: Per-list consent filter
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated list memberships, each with its list embedded

        Raises:
            ApiError: Invalid filter or cursor Unauthorized Missing ``lists:read`` scope Contact not found Too many
                requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_contact_lists(
                account_id,
                id_or_email,
                limit=limit,
                after=after,
                before=before,
                subscription_status=subscription_status,
                request_options=request_options,
            ),
        )

    def get_list(
        self, account_id: UUID, list_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactList:
        """Returns one account-scoped list, including ``contact_count``.

        Args:
            account_id: Account ID
            list_id: List ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List

        Raises:
            ApiError: Malformed ``list_id`` Unauthorized Missing ``lists:read`` scope List not found Too many requests
                Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_list(account_id, list_id, request_options=request_options))

    def get_list_contacts(
        self,
        account_id: UUID,
        list_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        subscription_status: SubscriptionStatusVariantIvzoybOrStr | None = None,
        email: EmailStr | None = None,
        include_contacts: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PaginatedListContactsResponse:
        """Returns one list's members, newest first on the membership's own ``(created_at, id)``. Each item carries the
        membership, its ``contact_id``, and the contact's normalized email; ``include_contacts=true`` embeds the whole
        contact and additionally requires the ``contacts:read`` scope. ``after`` and ``before`` are mutually exclusive.

        ``subscription_status=confirmed`` answers who a campaign on this list can reach, subject to the account-wide
        checks campaign initialization also applies. The filter accepts ``complained`` as well, because such a
        membership exists and must be findable even though no caller can write that status.

        Args:
            account_id: Account ID
            list_id: List ID
            limit: Maximum number of memberships to return
            after: Cursor for the next page; cannot be combined with ``before``
            before: Cursor for the previous page; cannot be combined with ``after``
            subscription_status: Per-list consent filter
            email: Exact email filter. The value is normalized before it is compared, so one that is empty or all
                whitespace filters nothing and the full collection is returned. It is compared against the address as
                stored, so an address that was stored unnormalized renders normalized in this collection and is still
                not matched by this filter.
            include_contacts: Embed the whole contact in every item. Requires the ``contacts:read`` scope in addition to
                ``lists:read``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated list memberships

        Raises:
            ApiError: Malformed ``list_id``, invalid filter, or invalid cursor Unauthorized Missing ``lists:read``
                scope, or ``include_contacts=true`` without the ``contacts:read`` scope. The expansion check runs before
                the list is resolved, so an unauthorized expansion naming a list that does not exist answers 403 rather
                than 404. List not found Too many requests Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_list_contacts(
                account_id,
                list_id,
                limit=limit,
                after=after,
                before=before,
                subscription_status=subscription_status,
                email=email,
                include_contacts=include_contacts,
                request_options=request_options,
            ),
        )

    def get_lists(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PaginatedContactListsResponse:
        r"""Returns the account's lists in newest-first ``(created_at, id)`` order. ``after`` and ``before`` are
        mutually exclusive. Every list carries ``contact_count``, the number of members a campaign to it would reach.

        Args:
            account_id: Account ID
            limit: Maximum number of lists to return
            after: Cursor for the next page; cannot be combined with ``before``
            before: Cursor for the previous page; cannot be combined with ``after``
            name: Case-insensitive substring match on the list name. ``%``, ``_``, and ``\`` match literally rather than
                as wildcards. The value is trimmed before it is matched, so one that is empty or all whitespace filters
                nothing and the full collection is returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated lists

        Raises:
            ApiError: Invalid filter or cursor Unauthorized Missing ``lists:read`` scope Too many requests Internal
                server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_lists(
                account_id, limit=limit, after=after, before=before, name=name, request_options=request_options
            ),
        )

    def update_list(
        self,
        account_id: UUID,
        list_id: UUID,
        body: UpdateContactListRequest | UpdateContactListRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ContactList:
        """Partially updates one account-scoped list. An omitted or null property leaves the stored value unchanged; a
        present ``tags`` array replaces the stored tags, and an empty one clears them. A stored value that breaks a
        bound this API introduces reads back fine and fails only when it is re-sent here.

        Args:
            account_id: Account ID
            list_id: List ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated list

        Raises:
            ApiError: Malformed ``list_id``, invalid request body, or a property that is not writable Unauthorized
                Missing ``lists:write`` scope List not found Too many requests Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.update_list(account_id, list_id, body, request_options=request_options))

    def upsert_list_contact(
        self,
        account_id: UUID,
        list_id: UUID,
        id_or_email: str,
        body: UpsertListContactRequest | UpsertListContactRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListContact:
        """Adds one existing contact to one list, or updates the membership that is already there, and returns the
        membership either way. No contact is created.

        A membership this call creates is ``confirmed`` unless the body names another status. On a membership that
        already exists, a body naming no status leaves the stored status exactly as it is: a PUT is not an implicit
        resubscribe, and naming a status is the deliberate act that may resubscribe. A write that names the status the
        membership already holds changes nothing at all, ``updated_at`` included, so a retry leaves the row identical.

        ``confirmed`` sets ``subscribed_at`` and clears ``unsubscribed_at``; ``unsubscribed`` sets ``unsubscribed_at``
        and leaves ``subscribed_at`` as it was; ``unconfirmed`` sets neither.

        UUID-shaped path values resolve by ID; all other values resolve by trimmed, lowercased email. Email identifiers
        must be percent-encoded exactly once as URL path segments; pass a raw email to SDKs, including addresses such as
        ``user+tag@example.com``.

        Args:
            account_id: Account ID
            list_id: List ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The membership, whether this request created it or updated one

        Raises:
            ApiError: Malformed ``list_id``, an absent or non-object body, a property that is not writable, or a
                ``subscription_status`` outside ``confirmed``, ``unconfirmed``, and ``unsubscribed``. The body is
                validated before the membership is read, so naming ``complained`` is 400 whatever the stored row holds.
                Unauthorized Missing ``lists:write`` scope The list does not exist on this account, or no contact
                matches ``{id_or_email}``. The message says which. The membership is ``complained``: the contact
                reported this list as spam, that verdict is the mailbox provider's rather than the caller's, and writing
                over it would clear the only record of when the complaint landed. The membership is frozen and nothing
                is changed, including by a request naming no status. This conflict carries no idempotency headers. Too
                many requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.upsert_list_contact(
                account_id, list_id, id_or_email, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ListsWithRawResponse:
        return self._with_raw_response


class AsyncLists:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListsWithRawResponse(client, server, auth)

    async def batch_add_list_contacts(
        self,
        account_id: UUID,
        list_id: UUID,
        body: BatchAddListContactsRequest | BatchAddListContactsRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchAddListContactsResponse:
        """Synchronously adds one through 1,000 existing contacts to one list. This operation only ever inserts: an
        entry whose membership already exists is reported ``already_member`` and the stored row is left exactly as it
        stands, whatever its status, so bulk work can never erase an unsubscribe. A membership it creates is
        ``confirmed``. No contact is created, and an entry naming nobody in this account is reported ``not_found``.

        One malformed entry does not cost the others their result. An entry is reported ``invalid`` when it is not an
        object, names neither or both of ``email`` and ``id``, carries any other property, holds an ``id`` that is not a
        string or not a UUID, or an ``email`` that is not a string or fails the validation contact writes apply, or
        repeats an identifier another entry already used. Duplicates are counted on the normalized identifier, so
        ``A@x.com`` and ``a@x.com`` are one identifier and both entries fail. A contact named twice by different kinds
        of identifier is settled by payload order: the earliest position that would create the membership takes
        ``added``, and every later one takes ``already_member``. An unknown property beside ``data`` is still a 400 for
        the whole request.

        The memberships and the optional idempotency replay response commit atomically and use the ordinary 24-hour
        replay window. Every status this operation's handler produces is stored and replayable: the 200, the 404 for a
        list that is not there, and each of the 400s below. Reusing a key with a different method, resolved path, or
        semantic JSON payload returns 422. An identical keyed request replays the same status and a semantically
        equivalent JSON response.

        Measured pacing guidance: batch size is a cap, not a throughput target. Measure end-to-end latency with
        representative data, submit the next synchronous batch only after the previous response, and reduce batch size
        or pace requests when latency grows. Honor 429 responses before continuing; the API makes no fixed throughput
        guarantee.

        Args:
            account_id: Account ID
            list_id: List ID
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
            Ordered per-entry outcomes

        Raises:
            ApiError: A malformed ``list_id``, a body that is not a single JSON object, an unknown property beside
                ``data``, a ``data`` that is absent, null or not an array, an empty ``data`` array, or more than 1,000
                entries. An identical keyed retry replays the stored response with ``Idempotent-Replayed: true``.
                Unauthorized Missing ``lists:write`` scope List not found. The handler produces this status, so it is
                stored against the idempotency key: an identical keyed retry replays it with ``Idempotent-Replayed:
                true`` rather than looking the list up again. Request in progress. This response always includes
                ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use that header
                tuple, not the human-readable message, to distinguish this retryable idempotency state from other HTTP
                409s. Idempotency key was already used with a different HTTP method, resolved request path, or request
                body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Too many requests
                Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_add_list_contacts(
                account_id, list_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def create_list(
        self,
        account_id: UUID,
        body: CreateContactListRequest | CreateContactListRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ContactList:
        """Creates one list. Lists are static, private, and single opt-in, and names are not unique within an account. A
        new list has no members, so its ``contact_count`` is 0.

        The optional ``Idempotency-Key`` follows the ordinary 24-hour v2 replay contract. An identical request replays
        the same status and semantically equivalent JSON body with ``Idempotent-Replayed: true``. Reusing the key with a
        different method, resolved path, or semantic JSON payload returns 422.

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
            List created successfully

        Raises:
            ApiError: Invalid request body, or a property that is not writable. An identical keyed retry replays the
                stored response with ``Idempotent-Replayed: true``. Unauthorized Missing ``lists:write`` scope Request
                in progress. This response always includes ``Idempotent-Replayed: false`` and a positive integer
                ``Retry-After``. Clients must use that header tuple, not the human-readable message, to distinguish this
                retryable idempotency state from other HTTP 409s. Idempotency key was already used with a different HTTP
                method, resolved request path, or request body. This response includes neither ``Idempotent-Replayed``
                nor ``Retry-After``. Too many requests Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_list(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def delete_list(
        self, account_id: UUID, list_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Soft-deletes one account-scoped list. The list stops being readable and stops contributing recipients to any
        campaign, but every membership row is kept, so deleting a list never discards the record that someone
        unsubscribed from it or reported it as spam. Those memberships stop being readable with the list: this list
        answers 404 afterwards, and it no longer appears among a contact's lists.

        Deleting a list that is already gone returns 404, so a client retrying to convergence converges.

        Args:
            account_id: Account ID
            list_id: List ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List deleted

        Raises:
            ApiError: Malformed ``list_id`` Unauthorized Missing ``lists:delete`` scope List not found A campaign that
                still needs this list references it. Campaigns in ``draft``, ``validating``, ``scheduled``, ``sending``,
                ``paused``, or ``waiting_for_review`` block the delete, while ``sent``, ``failed``, and ``canceled``
                campaigns do not. This conflict carries no idempotency headers. Too many requests Internal server error
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.delete_list(account_id, list_id, request_options=request_options))

    async def delete_list_contact(
        self,
        account_id: UUID,
        list_id: UUID,
        id_or_email: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SuccessResponse:
        """Removes one contact from one list. UUID-shaped path values resolve by ID; all other values resolve by
        trimmed, lowercased email. Email identifiers must be percent-encoded exactly once as URL path segments; pass a
        raw email to SDKs, including addresses such as ``user+tag@example.com``.

        This deletes the membership row, and with it any record that the contact unsubscribed from this list, so
        re-adding them later is silent. Prefer unsubscribe over delete when the intent is only to prevent marketing
        delivery: ``PUT`` the same path with ``{"subscription_status": "unsubscribed"}`` instead, which is reversible
        and keeps the record. A ``complained`` membership, one whose contact reported the list as spam, cannot be
        removed and returns 409, so the contact cannot be added back as ``confirmed``. Removing a membership that is not
        there returns 404.

        Args:
            account_id: Account ID
            list_id: List ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Contact removed from the list

        Raises:
            ApiError: Malformed ``list_id`` Unauthorized Missing ``lists:write`` scope The list does not exist on this
                account, no contact matches ``{id_or_email}``, or the contact is not on this list. The message says
                which. The contact reported this list as spam; the membership is kept Too many requests Internal server
                error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_list_contact(
                account_id, list_id, id_or_email, request_options=request_options
            ),
        )

    async def get_contact_lists(
        self,
        account_id: UUID,
        id_or_email: str,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        subscription_status: SubscriptionStatusVariantIvzoybOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PaginatedListContactsResponse:
        """Returns the lists one contact is on, newest first on the membership's own ``(created_at, id)``. Each item
        carries the membership with the list embedded, and soft-deleted lists are excluded. This is the reverse of ``GET
        /v2/accounts/{account_id}/lists/{list_id}/contacts``, and the only way to answer what one person is subscribed
        to without walking every list. ``after`` and ``before`` are mutually exclusive.

        UUID-shaped path values resolve by ID; all other values resolve by trimmed, lowercased email. Email identifiers
        must be percent-encoded exactly once as URL path segments; pass a raw email to SDKs, including addresses such as
        ``user+tag@example.com``.

        To stop marketing mail to someone everywhere at once, `PUT /v2/accounts/{account_id}/contacts/{id_or_email}`
        with ``{"unsubscribed": true}``; there is no remove-from-all-lists operation. That is an account-wide verdict
        campaigns honour, and it does not change any membership here: every row still reads back with the status it
        holds, though the contact no longer counts toward any list's ``contact_count``. To record the decision on one
        list, ``PUT`` that membership with ``{"subscription_status": "unsubscribed"}``.

        Args:
            account_id: Account ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            limit: Maximum number of memberships to return
            after: Cursor for the next page; cannot be combined with ``before``
            before: Cursor for the previous page; cannot be combined with ``after``
            subscription_status: Per-list consent filter
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated list memberships, each with its list embedded

        Raises:
            ApiError: Invalid filter or cursor Unauthorized Missing ``lists:read`` scope Contact not found Too many
                requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_contact_lists(
                account_id,
                id_or_email,
                limit=limit,
                after=after,
                before=before,
                subscription_status=subscription_status,
                request_options=request_options,
            ),
        )

    async def get_list(
        self, account_id: UUID, list_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactList:
        """Returns one account-scoped list, including ``contact_count``.

        Args:
            account_id: Account ID
            list_id: List ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List

        Raises:
            ApiError: Malformed ``list_id`` Unauthorized Missing ``lists:read`` scope List not found Too many requests
                Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.get_list(account_id, list_id, request_options=request_options))

    async def get_list_contacts(
        self,
        account_id: UUID,
        list_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        subscription_status: SubscriptionStatusVariantIvzoybOrStr | None = None,
        email: EmailStr | None = None,
        include_contacts: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PaginatedListContactsResponse:
        """Returns one list's members, newest first on the membership's own ``(created_at, id)``. Each item carries the
        membership, its ``contact_id``, and the contact's normalized email; ``include_contacts=true`` embeds the whole
        contact and additionally requires the ``contacts:read`` scope. ``after`` and ``before`` are mutually exclusive.

        ``subscription_status=confirmed`` answers who a campaign on this list can reach, subject to the account-wide
        checks campaign initialization also applies. The filter accepts ``complained`` as well, because such a
        membership exists and must be findable even though no caller can write that status.

        Args:
            account_id: Account ID
            list_id: List ID
            limit: Maximum number of memberships to return
            after: Cursor for the next page; cannot be combined with ``before``
            before: Cursor for the previous page; cannot be combined with ``after``
            subscription_status: Per-list consent filter
            email: Exact email filter. The value is normalized before it is compared, so one that is empty or all
                whitespace filters nothing and the full collection is returned. It is compared against the address as
                stored, so an address that was stored unnormalized renders normalized in this collection and is still
                not matched by this filter.
            include_contacts: Embed the whole contact in every item. Requires the ``contacts:read`` scope in addition to
                ``lists:read``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated list memberships

        Raises:
            ApiError: Malformed ``list_id``, invalid filter, or invalid cursor Unauthorized Missing ``lists:read``
                scope, or ``include_contacts=true`` without the ``contacts:read`` scope. The expansion check runs before
                the list is resolved, so an unauthorized expansion naming a list that does not exist answers 403 rather
                than 404. List not found Too many requests Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_list_contacts(
                account_id,
                list_id,
                limit=limit,
                after=after,
                before=before,
                subscription_status=subscription_status,
                email=email,
                include_contacts=include_contacts,
                request_options=request_options,
            ),
        )

    async def get_lists(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PaginatedContactListsResponse:
        r"""Returns the account's lists in newest-first ``(created_at, id)`` order. ``after`` and ``before`` are
        mutually exclusive. Every list carries ``contact_count``, the number of members a campaign to it would reach.

        Args:
            account_id: Account ID
            limit: Maximum number of lists to return
            after: Cursor for the next page; cannot be combined with ``before``
            before: Cursor for the previous page; cannot be combined with ``after``
            name: Case-insensitive substring match on the list name. ``%``, ``_``, and ``\`` match literally rather than
                as wildcards. The value is trimmed before it is matched, so one that is empty or all whitespace filters
                nothing and the full collection is returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated lists

        Raises:
            ApiError: Invalid filter or cursor Unauthorized Missing ``lists:read`` scope Too many requests Internal
                server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_lists(
                account_id, limit=limit, after=after, before=before, name=name, request_options=request_options
            ),
        )

    async def update_list(
        self,
        account_id: UUID,
        list_id: UUID,
        body: UpdateContactListRequest | UpdateContactListRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ContactList:
        """Partially updates one account-scoped list. An omitted or null property leaves the stored value unchanged; a
        present ``tags`` array replaces the stored tags, and an empty one clears them. A stored value that breaks a
        bound this API introduces reads back fine and fails only when it is re-sent here.

        Args:
            account_id: Account ID
            list_id: List ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated list

        Raises:
            ApiError: Malformed ``list_id``, invalid request body, or a property that is not writable Unauthorized
                Missing ``lists:write`` scope List not found Too many requests Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.update_list(account_id, list_id, body, request_options=request_options)
        )

    async def upsert_list_contact(
        self,
        account_id: UUID,
        list_id: UUID,
        id_or_email: str,
        body: UpsertListContactRequest | UpsertListContactRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListContact:
        """Adds one existing contact to one list, or updates the membership that is already there, and returns the
        membership either way. No contact is created.

        A membership this call creates is ``confirmed`` unless the body names another status. On a membership that
        already exists, a body naming no status leaves the stored status exactly as it is: a PUT is not an implicit
        resubscribe, and naming a status is the deliberate act that may resubscribe. A write that names the status the
        membership already holds changes nothing at all, ``updated_at`` included, so a retry leaves the row identical.

        ``confirmed`` sets ``subscribed_at`` and clears ``unsubscribed_at``; ``unsubscribed`` sets ``unsubscribed_at``
        and leaves ``subscribed_at`` as it was; ``unconfirmed`` sets neither.

        UUID-shaped path values resolve by ID; all other values resolve by trimmed, lowercased email. Email identifiers
        must be percent-encoded exactly once as URL path segments; pass a raw email to SDKs, including addresses such as
        ``user+tag@example.com``.

        Args:
            account_id: Account ID
            list_id: List ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The membership, whether this request created it or updated one

        Raises:
            ApiError: Malformed ``list_id``, an absent or non-object body, a property that is not writable, or a
                ``subscription_status`` outside ``confirmed``, ``unconfirmed``, and ``unsubscribed``. The body is
                validated before the membership is read, so naming ``complained`` is 400 whatever the stored row holds.
                Unauthorized Missing ``lists:write`` scope The list does not exist on this account, or no contact
                matches ``{id_or_email}``. The message says which. The membership is ``complained``: the contact
                reported this list as spam, that verdict is the mailbox provider's rather than the caller's, and writing
                over it would clear the only record of when the complaint landed. The membership is frozen and nothing
                is changed, including by a request naming no status. This conflict carries no idempotency headers. Too
                many requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.upsert_list_contact(
                account_id, list_id, id_or_email, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncListsWithRawResponse:
        return self._with_raw_response


class ListsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_add_list_contacts(
        self,
        account_id: UUID,
        list_id: UUID,
        body: BatchAddListContactsRequest | BatchAddListContactsRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchAddListContactsResponse, BatchAddListContactsErrorBody]:
        """Synchronously adds one through 1,000 existing contacts to one list. This operation only ever inserts: an
        entry whose membership already exists is reported ``already_member`` and the stored row is left exactly as it
        stands, whatever its status, so bulk work can never erase an unsubscribe. A membership it creates is
        ``confirmed``. No contact is created, and an entry naming nobody in this account is reported ``not_found``.

        One malformed entry does not cost the others their result. An entry is reported ``invalid`` when it is not an
        object, names neither or both of ``email`` and ``id``, carries any other property, holds an ``id`` that is not a
        string or not a UUID, or an ``email`` that is not a string or fails the validation contact writes apply, or
        repeats an identifier another entry already used. Duplicates are counted on the normalized identifier, so
        ``A@x.com`` and ``a@x.com`` are one identifier and both entries fail. A contact named twice by different kinds
        of identifier is settled by payload order: the earliest position that would create the membership takes
        ``added``, and every later one takes ``already_member``. An unknown property beside ``data`` is still a 400 for
        the whole request.

        The memberships and the optional idempotency replay response commit atomically and use the ordinary 24-hour
        replay window. Every status this operation's handler produces is stored and replayable: the 200, the 404 for a
        list that is not there, and each of the 400s below. Reusing a key with a different method, resolved path, or
        semantic JSON payload returns 422. An identical keyed request replays the same status and a semantically
        equivalent JSON response.

        Measured pacing guidance: batch size is a cap, not a throughput target. Measure end-to-end latency with
        representative data, submit the next synchronous batch only after the previous response, and reduce batch size
        or pace requests when latency grows. Honor 429 responses before continuing; the API makes no fixed throughput
        guarantee.

        Args:
            account_id: Account ID
            list_id: List ID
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
            url_template=self._server.default("/v2/accounts/{account_id}/lists/{list_id}/contacts/batch"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("list_id", list_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[BatchAddListContactsRequest | BatchAddListContactsRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[BatchAddListContactsResponse],
            error_mapper=batch_add_list_contacts_error_mapper,
            request_options=request_options,
        )

    def create_list(
        self,
        account_id: UUID,
        body: CreateContactListRequest | CreateContactListRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactList, CreateListErrorBody]:
        """Creates one list. Lists are static, private, and single opt-in, and names are not unique within an account. A
        new list has no members, so its ``contact_count`` is 0.

        The optional ``Idempotency-Key`` follows the ordinary 24-hour v2 replay contract. An identical request replays
        the same status and semantically equivalent JSON body with ``Idempotent-Replayed: true``. Reusing the key with a
        different method, resolved path, or semantic JSON payload returns 422.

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
            url_template=self._server.default("/v2/accounts/{account_id}/lists"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateContactListRequest | CreateContactListRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[ContactList],
            error_mapper=create_list_error_mapper,
            request_options=request_options,
        )

    def delete_list(
        self, account_id: UUID, list_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteListErrorBody]:
        """Soft-deletes one account-scoped list. The list stops being readable and stops contributing recipients to any
        campaign, but every membership row is kept, so deleting a list never discards the record that someone
        unsubscribed from it or reported it as spam. Those memberships stop being readable with the list: this list
        answers 404 afterwards, and it no longer appears among a contact's lists.

        Deleting a list that is already gone returns 404, so a client retrying to convergence converges.

        Args:
            account_id: Account ID
            list_id: List ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/lists/{list_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("list_id", list_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SuccessResponse],
            error_mapper=delete_list_error_mapper,
            request_options=request_options,
        )

    def delete_list_contact(
        self, account_id: UUID, list_id: UUID, id_or_email: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteListContactErrorBody]:
        """Removes one contact from one list. UUID-shaped path values resolve by ID; all other values resolve by
        trimmed, lowercased email. Email identifiers must be percent-encoded exactly once as URL path segments; pass a
        raw email to SDKs, including addresses such as ``user+tag@example.com``.

        This deletes the membership row, and with it any record that the contact unsubscribed from this list, so
        re-adding them later is silent. Prefer unsubscribe over delete when the intent is only to prevent marketing
        delivery: ``PUT`` the same path with ``{"subscription_status": "unsubscribed"}`` instead, which is reversible
        and keeps the record. A ``complained`` membership, one whose contact reported the list as spam, cannot be
        removed and returns 409, so the contact cannot be added back as ``confirmed``. Removing a membership that is not
        there returns 404.

        Args:
            account_id: Account ID
            list_id: List ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/lists/{list_id}/contacts/{id_or_email}"),
            path_params=[
                param[UUID]("account_id", account_id),
                param[UUID]("list_id", list_id),
                param[str]("id_or_email", id_or_email),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SuccessResponse],
            error_mapper=delete_list_contact_error_mapper,
            request_options=request_options,
        )

    def get_contact_lists(
        self,
        account_id: UUID,
        id_or_email: str,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        subscription_status: SubscriptionStatusVariantIvzoybOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedListContactsResponse, GetContactListsErrorBody]:
        """Returns the lists one contact is on, newest first on the membership's own ``(created_at, id)``. Each item
        carries the membership with the list embedded, and soft-deleted lists are excluded. This is the reverse of ``GET
        /v2/accounts/{account_id}/lists/{list_id}/contacts``, and the only way to answer what one person is subscribed
        to without walking every list. ``after`` and ``before`` are mutually exclusive.

        UUID-shaped path values resolve by ID; all other values resolve by trimmed, lowercased email. Email identifiers
        must be percent-encoded exactly once as URL path segments; pass a raw email to SDKs, including addresses such as
        ``user+tag@example.com``.

        To stop marketing mail to someone everywhere at once, `PUT /v2/accounts/{account_id}/contacts/{id_or_email}`
        with ``{"unsubscribed": true}``; there is no remove-from-all-lists operation. That is an account-wide verdict
        campaigns honour, and it does not change any membership here: every row still reads back with the status it
        holds, though the contact no longer counts toward any list's ``contact_count``. To record the decision on one
        list, ``PUT`` that membership with ``{"subscription_status": "unsubscribed"}``.

        Args:
            account_id: Account ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            limit: Maximum number of memberships to return
            after: Cursor for the next page; cannot be combined with ``before``
            before: Cursor for the previous page; cannot be combined with ``after``
            subscription_status: Per-list consent filter
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/contacts/{id_or_email}/lists"),
            path_params=[param[UUID]("account_id", account_id), param[str]("id_or_email", id_or_email)],
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
                param[SubscriptionStatusVariantIvzoybOrStr | None]("subscription_status", subscription_status),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[PaginatedListContactsResponse],
            error_mapper=get_contact_lists_error_mapper,
            request_options=request_options,
        )

    def get_list(
        self, account_id: UUID, list_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactList, GetListErrorBody]:
        """Returns one account-scoped list, including ``contact_count``.

        Args:
            account_id: Account ID
            list_id: List ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/lists/{list_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("list_id", list_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[ContactList],
            error_mapper=get_list_error_mapper,
            request_options=request_options,
        )

    def get_list_contacts(
        self,
        account_id: UUID,
        list_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        subscription_status: SubscriptionStatusVariantIvzoybOrStr | None = None,
        email: EmailStr | None = None,
        include_contacts: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedListContactsResponse, GetListContactsErrorBody]:
        """Returns one list's members, newest first on the membership's own ``(created_at, id)``. Each item carries the
        membership, its ``contact_id``, and the contact's normalized email; ``include_contacts=true`` embeds the whole
        contact and additionally requires the ``contacts:read`` scope. ``after`` and ``before`` are mutually exclusive.

        ``subscription_status=confirmed`` answers who a campaign on this list can reach, subject to the account-wide
        checks campaign initialization also applies. The filter accepts ``complained`` as well, because such a
        membership exists and must be findable even though no caller can write that status.

        Args:
            account_id: Account ID
            list_id: List ID
            limit: Maximum number of memberships to return
            after: Cursor for the next page; cannot be combined with ``before``
            before: Cursor for the previous page; cannot be combined with ``after``
            subscription_status: Per-list consent filter
            email: Exact email filter. The value is normalized before it is compared, so one that is empty or all
                whitespace filters nothing and the full collection is returned. It is compared against the address as
                stored, so an address that was stored unnormalized renders normalized in this collection and is still
                not matched by this filter.
            include_contacts: Embed the whole contact in every item. Requires the ``contacts:read`` scope in addition to
                ``lists:read``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/lists/{list_id}/contacts"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("list_id", list_id)],
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
                param[SubscriptionStatusVariantIvzoybOrStr | None]("subscription_status", subscription_status),
                param[EmailStr | None]("email", email),
                param[bool | None]("include_contacts", include_contacts),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[PaginatedListContactsResponse],
            error_mapper=get_list_contacts_error_mapper,
            request_options=request_options,
        )

    def get_lists(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedContactListsResponse, GetListsErrorBody]:
        r"""Returns the account's lists in newest-first ``(created_at, id)`` order. ``after`` and ``before`` are
        mutually exclusive. Every list carries ``contact_count``, the number of members a campaign to it would reach.

        Args:
            account_id: Account ID
            limit: Maximum number of lists to return
            after: Cursor for the next page; cannot be combined with ``before``
            before: Cursor for the previous page; cannot be combined with ``after``
            name: Case-insensitive substring match on the list name. ``%``, ``_``, and ``\`` match literally rather than
                as wildcards. The value is trimmed before it is matched, so one that is empty or all whitespace filters
                nothing and the full collection is returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/lists"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
                param[str | None]("name", name),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[PaginatedContactListsResponse],
            error_mapper=get_lists_error_mapper,
            request_options=request_options,
        )

    def update_list(
        self,
        account_id: UUID,
        list_id: UUID,
        body: UpdateContactListRequest | UpdateContactListRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactList, UpdateListErrorBody]:
        """Partially updates one account-scoped list. An omitted or null property leaves the stored value unchanged; a
        present ``tags`` array replaces the stored tags, and an empty one clears them. A stored value that breaks a
        bound this API introduces reads back fine and fails only when it is re-sent here.

        Args:
            account_id: Account ID
            list_id: List ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/accounts/{account_id}/lists/{list_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("list_id", list_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateContactListRequest | UpdateContactListRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[ContactList],
            error_mapper=update_list_error_mapper,
            request_options=request_options,
        )

    def upsert_list_contact(
        self,
        account_id: UUID,
        list_id: UUID,
        id_or_email: str,
        body: UpsertListContactRequest | UpsertListContactRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListContact, UpsertListContactErrorBody]:
        """Adds one existing contact to one list, or updates the membership that is already there, and returns the
        membership either way. No contact is created.

        A membership this call creates is ``confirmed`` unless the body names another status. On a membership that
        already exists, a body naming no status leaves the stored status exactly as it is: a PUT is not an implicit
        resubscribe, and naming a status is the deliberate act that may resubscribe. A write that names the status the
        membership already holds changes nothing at all, ``updated_at`` included, so a retry leaves the row identical.

        ``confirmed`` sets ``subscribed_at`` and clears ``unsubscribed_at``; ``unsubscribed`` sets ``unsubscribed_at``
        and leaves ``subscribed_at`` as it was; ``unconfirmed`` sets neither.

        UUID-shaped path values resolve by ID; all other values resolve by trimmed, lowercased email. Email identifiers
        must be percent-encoded exactly once as URL path segments; pass a raw email to SDKs, including addresses such as
        ``user+tag@example.com``.

        Args:
            account_id: Account ID
            list_id: List ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/accounts/{account_id}/lists/{list_id}/contacts/{id_or_email}"),
            path_params=[
                param[UUID]("account_id", account_id),
                param[UUID]("list_id", list_id),
                param[str]("id_or_email", id_or_email),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpsertListContactRequest | UpsertListContactRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[ListContact],
            error_mapper=upsert_list_contact_error_mapper,
            request_options=request_options,
        )


class AsyncListsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_add_list_contacts(
        self,
        account_id: UUID,
        list_id: UUID,
        body: BatchAddListContactsRequest | BatchAddListContactsRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchAddListContactsResponse, BatchAddListContactsErrorBody]:
        """Synchronously adds one through 1,000 existing contacts to one list. This operation only ever inserts: an
        entry whose membership already exists is reported ``already_member`` and the stored row is left exactly as it
        stands, whatever its status, so bulk work can never erase an unsubscribe. A membership it creates is
        ``confirmed``. No contact is created, and an entry naming nobody in this account is reported ``not_found``.

        One malformed entry does not cost the others their result. An entry is reported ``invalid`` when it is not an
        object, names neither or both of ``email`` and ``id``, carries any other property, holds an ``id`` that is not a
        string or not a UUID, or an ``email`` that is not a string or fails the validation contact writes apply, or
        repeats an identifier another entry already used. Duplicates are counted on the normalized identifier, so
        ``A@x.com`` and ``a@x.com`` are one identifier and both entries fail. A contact named twice by different kinds
        of identifier is settled by payload order: the earliest position that would create the membership takes
        ``added``, and every later one takes ``already_member``. An unknown property beside ``data`` is still a 400 for
        the whole request.

        The memberships and the optional idempotency replay response commit atomically and use the ordinary 24-hour
        replay window. Every status this operation's handler produces is stored and replayable: the 200, the 404 for a
        list that is not there, and each of the 400s below. Reusing a key with a different method, resolved path, or
        semantic JSON payload returns 422. An identical keyed request replays the same status and a semantically
        equivalent JSON response.

        Measured pacing guidance: batch size is a cap, not a throughput target. Measure end-to-end latency with
        representative data, submit the next synchronous batch only after the previous response, and reduce batch size
        or pace requests when latency grows. Honor 429 responses before continuing; the API makes no fixed throughput
        guarantee.

        Args:
            account_id: Account ID
            list_id: List ID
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
            url_template=self._server.default("/v2/accounts/{account_id}/lists/{list_id}/contacts/batch"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("list_id", list_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[BatchAddListContactsRequest | BatchAddListContactsRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[BatchAddListContactsResponse],
            error_mapper=batch_add_list_contacts_error_mapper,
            request_options=request_options,
        )

    async def create_list(
        self,
        account_id: UUID,
        body: CreateContactListRequest | CreateContactListRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactList, CreateListErrorBody]:
        """Creates one list. Lists are static, private, and single opt-in, and names are not unique within an account. A
        new list has no members, so its ``contact_count`` is 0.

        The optional ``Idempotency-Key`` follows the ordinary 24-hour v2 replay contract. An identical request replays
        the same status and semantically equivalent JSON body with ``Idempotent-Replayed: true``. Reusing the key with a
        different method, resolved path, or semantic JSON payload returns 422.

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
            url_template=self._server.default("/v2/accounts/{account_id}/lists"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateContactListRequest | CreateContactListRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[ContactList],
            error_mapper=create_list_error_mapper,
            request_options=request_options,
        )

    async def delete_list(
        self, account_id: UUID, list_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteListErrorBody]:
        """Soft-deletes one account-scoped list. The list stops being readable and stops contributing recipients to any
        campaign, but every membership row is kept, so deleting a list never discards the record that someone
        unsubscribed from it or reported it as spam. Those memberships stop being readable with the list: this list
        answers 404 afterwards, and it no longer appears among a contact's lists.

        Deleting a list that is already gone returns 404, so a client retrying to convergence converges.

        Args:
            account_id: Account ID
            list_id: List ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/lists/{list_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("list_id", list_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SuccessResponse],
            error_mapper=delete_list_error_mapper,
            request_options=request_options,
        )

    async def delete_list_contact(
        self,
        account_id: UUID,
        list_id: UUID,
        id_or_email: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SuccessResponse, DeleteListContactErrorBody]:
        """Removes one contact from one list. UUID-shaped path values resolve by ID; all other values resolve by
        trimmed, lowercased email. Email identifiers must be percent-encoded exactly once as URL path segments; pass a
        raw email to SDKs, including addresses such as ``user+tag@example.com``.

        This deletes the membership row, and with it any record that the contact unsubscribed from this list, so
        re-adding them later is silent. Prefer unsubscribe over delete when the intent is only to prevent marketing
        delivery: ``PUT`` the same path with ``{"subscription_status": "unsubscribed"}`` instead, which is reversible
        and keeps the record. A ``complained`` membership, one whose contact reported the list as spam, cannot be
        removed and returns 409, so the contact cannot be added back as ``confirmed``. Removing a membership that is not
        there returns 404.

        Args:
            account_id: Account ID
            list_id: List ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/lists/{list_id}/contacts/{id_or_email}"),
            path_params=[
                param[UUID]("account_id", account_id),
                param[UUID]("list_id", list_id),
                param[str]("id_or_email", id_or_email),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SuccessResponse],
            error_mapper=delete_list_contact_error_mapper,
            request_options=request_options,
        )

    async def get_contact_lists(
        self,
        account_id: UUID,
        id_or_email: str,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        subscription_status: SubscriptionStatusVariantIvzoybOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedListContactsResponse, GetContactListsErrorBody]:
        """Returns the lists one contact is on, newest first on the membership's own ``(created_at, id)``. Each item
        carries the membership with the list embedded, and soft-deleted lists are excluded. This is the reverse of ``GET
        /v2/accounts/{account_id}/lists/{list_id}/contacts``, and the only way to answer what one person is subscribed
        to without walking every list. ``after`` and ``before`` are mutually exclusive.

        UUID-shaped path values resolve by ID; all other values resolve by trimmed, lowercased email. Email identifiers
        must be percent-encoded exactly once as URL path segments; pass a raw email to SDKs, including addresses such as
        ``user+tag@example.com``.

        To stop marketing mail to someone everywhere at once, `PUT /v2/accounts/{account_id}/contacts/{id_or_email}`
        with ``{"unsubscribed": true}``; there is no remove-from-all-lists operation. That is an account-wide verdict
        campaigns honour, and it does not change any membership here: every row still reads back with the status it
        holds, though the contact no longer counts toward any list's ``contact_count``. To record the decision on one
        list, ``PUT`` that membership with ``{"subscription_status": "unsubscribed"}``.

        Args:
            account_id: Account ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            limit: Maximum number of memberships to return
            after: Cursor for the next page; cannot be combined with ``before``
            before: Cursor for the previous page; cannot be combined with ``after``
            subscription_status: Per-list consent filter
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/contacts/{id_or_email}/lists"),
            path_params=[param[UUID]("account_id", account_id), param[str]("id_or_email", id_or_email)],
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
                param[SubscriptionStatusVariantIvzoybOrStr | None]("subscription_status", subscription_status),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[PaginatedListContactsResponse],
            error_mapper=get_contact_lists_error_mapper,
            request_options=request_options,
        )

    async def get_list(
        self, account_id: UUID, list_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactList, GetListErrorBody]:
        """Returns one account-scoped list, including ``contact_count``.

        Args:
            account_id: Account ID
            list_id: List ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/lists/{list_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("list_id", list_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[ContactList],
            error_mapper=get_list_error_mapper,
            request_options=request_options,
        )

    async def get_list_contacts(
        self,
        account_id: UUID,
        list_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        subscription_status: SubscriptionStatusVariantIvzoybOrStr | None = None,
        email: EmailStr | None = None,
        include_contacts: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedListContactsResponse, GetListContactsErrorBody]:
        """Returns one list's members, newest first on the membership's own ``(created_at, id)``. Each item carries the
        membership, its ``contact_id``, and the contact's normalized email; ``include_contacts=true`` embeds the whole
        contact and additionally requires the ``contacts:read`` scope. ``after`` and ``before`` are mutually exclusive.

        ``subscription_status=confirmed`` answers who a campaign on this list can reach, subject to the account-wide
        checks campaign initialization also applies. The filter accepts ``complained`` as well, because such a
        membership exists and must be findable even though no caller can write that status.

        Args:
            account_id: Account ID
            list_id: List ID
            limit: Maximum number of memberships to return
            after: Cursor for the next page; cannot be combined with ``before``
            before: Cursor for the previous page; cannot be combined with ``after``
            subscription_status: Per-list consent filter
            email: Exact email filter. The value is normalized before it is compared, so one that is empty or all
                whitespace filters nothing and the full collection is returned. It is compared against the address as
                stored, so an address that was stored unnormalized renders normalized in this collection and is still
                not matched by this filter.
            include_contacts: Embed the whole contact in every item. Requires the ``contacts:read`` scope in addition to
                ``lists:read``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/lists/{list_id}/contacts"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("list_id", list_id)],
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
                param[SubscriptionStatusVariantIvzoybOrStr | None]("subscription_status", subscription_status),
                param[EmailStr | None]("email", email),
                param[bool | None]("include_contacts", include_contacts),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[PaginatedListContactsResponse],
            error_mapper=get_list_contacts_error_mapper,
            request_options=request_options,
        )

    async def get_lists(
        self,
        account_id: UUID,
        *,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedContactListsResponse, GetListsErrorBody]:
        r"""Returns the account's lists in newest-first ``(created_at, id)`` order. ``after`` and ``before`` are
        mutually exclusive. Every list carries ``contact_count``, the number of members a campaign to it would reach.

        Args:
            account_id: Account ID
            limit: Maximum number of lists to return
            after: Cursor for the next page; cannot be combined with ``before``
            before: Cursor for the previous page; cannot be combined with ``after``
            name: Case-insensitive substring match on the list name. ``%``, ``_``, and ``\`` match literally rather than
                as wildcards. The value is trimmed before it is matched, so one that is empty or all whitespace filters
                nothing and the full collection is returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/lists"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
                param[str | None]("name", name),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[PaginatedContactListsResponse],
            error_mapper=get_lists_error_mapper,
            request_options=request_options,
        )

    async def update_list(
        self,
        account_id: UUID,
        list_id: UUID,
        body: UpdateContactListRequest | UpdateContactListRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactList, UpdateListErrorBody]:
        """Partially updates one account-scoped list. An omitted or null property leaves the stored value unchanged; a
        present ``tags`` array replaces the stored tags, and an empty one clears them. A stored value that breaks a
        bound this API introduces reads back fine and fails only when it is re-sent here.

        Args:
            account_id: Account ID
            list_id: List ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/accounts/{account_id}/lists/{list_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("list_id", list_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateContactListRequest | UpdateContactListRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[ContactList],
            error_mapper=update_list_error_mapper,
            request_options=request_options,
        )

    async def upsert_list_contact(
        self,
        account_id: UUID,
        list_id: UUID,
        id_or_email: str,
        body: UpsertListContactRequest | UpsertListContactRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListContact, UpsertListContactErrorBody]:
        """Adds one existing contact to one list, or updates the membership that is already there, and returns the
        membership either way. No contact is created.

        A membership this call creates is ``confirmed`` unless the body names another status. On a membership that
        already exists, a body naming no status leaves the stored status exactly as it is: a PUT is not an implicit
        resubscribe, and naming a status is the deliberate act that may resubscribe. A write that names the status the
        membership already holds changes nothing at all, ``updated_at`` included, so a retry leaves the row identical.

        ``confirmed`` sets ``subscribed_at`` and clears ``unsubscribed_at``; ``unsubscribed`` sets ``unsubscribed_at``
        and leaves ``subscribed_at`` as it was; ``unconfirmed`` sets neither.

        UUID-shaped path values resolve by ID; all other values resolve by trimmed, lowercased email. Email identifiers
        must be percent-encoded exactly once as URL path segments; pass a raw email to SDKs, including addresses such as
        ``user+tag@example.com``.

        Args:
            account_id: Account ID
            list_id: List ID
            id_or_email: Contact UUID or email address. Percent-encode an email exactly once as a path segment; SDK
                callers pass the raw email value.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/accounts/{account_id}/lists/{list_id}/contacts/{id_or_email}"),
            path_params=[
                param[UUID]("account_id", account_id),
                param[UUID]("list_id", list_id),
                param[str]("id_or_email", id_or_email),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpsertListContactRequest | UpsertListContactRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[ListContact],
            error_mapper=upsert_list_contact_error_mapper,
            request_options=request_options,
        )
