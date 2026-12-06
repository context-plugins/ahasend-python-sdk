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
from ..errors.create_campaign_error import CreateCampaignErrorBody, create_campaign_error_mapper
from ..errors.delete_campaign_error import DeleteCampaignErrorBody, delete_campaign_error_mapper
from ..errors.duplicate_campaign_error import DuplicateCampaignErrorBody, duplicate_campaign_error_mapper
from ..errors.get_campaign_error import GetCampaignErrorBody, get_campaign_error_mapper
from ..errors.get_campaign_stats_error import GetCampaignStatsErrorBody, get_campaign_stats_error_mapper
from ..errors.list_campaign_recipients_error import (
    ListCampaignRecipientsErrorBody,
    list_campaign_recipients_error_mapper,
)
from ..errors.list_campaigns_error import ListCampaignsErrorBody, list_campaigns_error_mapper
from ..errors.send_campaign_error import SendCampaignErrorBody, send_campaign_error_mapper
from ..errors.test_campaign_error import TestCampaignErrorBody, test_campaign_error_mapper
from ..errors.unschedule_campaign_error import UnscheduleCampaignErrorBody, unschedule_campaign_error_mapper
from ..errors.update_campaign_error import UpdateCampaignErrorBody, update_campaign_error_mapper
from ..models.campaign import Campaign
from ..models.campaign_send import CampaignSend
from ..models.campaign_stats import CampaignStats
from ..models.campaign_test import CampaignTest
from ..models.create_campaign_request import CreateCampaignRequest, CreateCampaignRequestDict
from ..models.duplicate_campaign_request import DuplicateCampaignRequest, DuplicateCampaignRequestDict
from ..models.enums.campaign_status import CampaignStatusOrStr
from ..models.paginated_campaign_recipients_response import PaginatedCampaignRecipientsResponse
from ..models.paginated_campaigns_response import PaginatedCampaignsResponse
from ..models.send_campaign_request import SendCampaignRequest, SendCampaignRequestDict
from ..models.success_response import SuccessResponse
from ..models.test_campaign_request import TestCampaignRequest, TestCampaignRequestDict
from ..models.update_campaign_request import UpdateCampaignRequest, UpdateCampaignRequestDict
from ..server.server import Server


class Campaigns:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CampaignsWithRawResponse(client, server, auth)

    def create_campaign(
        self,
        account_id: UUID,
        body: CreateCampaignRequest | CreateCampaignRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Campaign:
        """Creates a draft marketing campaign. Every field but ``name`` is optional and can be set later with Update
        Campaign; the campaign answers its ``issues`` until it is ready to send.

        The design comes from ``content`` (``content.mjml`` makes an ``advanced`` design and ``content.html`` an
        ``html`` one), from an ``editor`` alone (an empty design the dashboard's editor opens), or from a campaign
        template named by ``template_id``, which the campaign copies. MJML is compiled in strict mode, and HTML must use
        full ``https://`` URLs for its images and stylesheets: the API cannot upload files.

        The subject, preview text, sender and reply-to are checked by the rules of the dashboard, and their refusals use
        the dashboard's sentences.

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
            Campaign created

        Raises:
            ApiError: Invalid request: the body or a field, a list or campaign template that does not exist. The message
                names the field and the problem. Unauthorized Missing ``campaigns:write`` scope Request in progress.
                This response always includes ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``.
                Clients must use that header tuple, not the human-readable message, to distinguish this retryable
                idempotency state from other HTTP 409s. Idempotency key was already used with a different HTTP method,
                resolved request path, or request body. This response includes neither ``Idempotent-Replayed`` nor
                ``Retry-After``. Too many requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.create_campaign(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def delete_campaign(
        self, account_id: UUID, campaign_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Deletes a draft campaign with its design and its list choices. A campaign that is not a draft cannot be
        deleted, and a second delete answers 404.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Campaign deleted

        Raises:
            ApiError: Invalid campaign_id Unauthorized Missing ``campaigns:delete`` scope Campaign not found The
                campaign is not a draft Too many requests Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(self._with_raw_response.delete_campaign(account_id, campaign_id, request_options=request_options))

    def duplicate_campaign(
        self,
        account_id: UUID,
        campaign_id: UUID,
        *,
        idempotency_key: str | None = None,
        body: DuplicateCampaignRequest | DuplicateCampaignRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Campaign:
        """Makes a new draft from a campaign in any status: a copy of its design, its subject, preview text, sender and
        reply-to address, and its lists that still exist, in the same order. The copy's design is its own.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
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
            Campaign duplicated

        Raises:
            ApiError: Invalid campaign_id, or an invalid body or name Unauthorized Missing ``campaigns:write`` scope
                Campaign not found Request in progress. This response always includes ``Idempotent-Replayed: false`` and
                a positive integer ``Retry-After``. Clients must use that header tuple, not the human-readable message,
                to distinguish this retryable idempotency state from other HTTP 409s. Idempotency key was already used
                with a different HTTP method, resolved request path, or request body. This response includes neither
                ``Idempotent-Replayed`` nor ``Retry-After``. Too many requests Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.duplicate_campaign(
                account_id, campaign_id, idempotency_key=idempotency_key, body=body, request_options=request_options
            ),
        )

    def get_campaign(
        self, account_id: UUID, campaign_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> Campaign:
        """Returns one of the account's campaigns with its lists, its content and, for a draft, the issues that keep it
        from being sent.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Campaign

        Raises:
            ApiError: Invalid campaign_id Unauthorized Missing ``campaigns:read`` scope Campaign not found Too many
                requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_campaign(account_id, campaign_id, request_options=request_options))

    def get_campaign_stats(
        self, account_id: UUID, campaign_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> CampaignStats:
        """Returns the numbers of a campaign: its live counters, its stored report and the rates from both, the numbers
        the dashboard's report shows. The stored report is recounted from time to time; a request that finds it missing
        or old asks for a recount and answers what is stored.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Campaign stats

        Raises:
            ApiError: Invalid campaign_id Unauthorized Missing ``campaigns:read`` scope Campaign not found Too many
                requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_campaign_stats(account_id, campaign_id, request_options=request_options)
        )

    def list_campaign_recipients(
        self,
        account_id: UUID,
        campaign_id: UUID,
        *,
        status: str | None = None,
        bounce_classification: str | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PaginatedCampaignRecipientsResponse:
        """Returns a cursor-paginated list of a campaign's recipients in one status or with one bounce classification,
        by contact ID, the highest first. Send exactly one of ``status`` and ``bounce_classification``.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
            status: A status as a key of the stats' ``by_status`` names it, such as ``Queued``, ``Delivered`` or
                ``Administratively Bounced``.
            bounce_classification: A key of the stats' ``by_bounce_classification``, except ``Unknown``, which has no
                recipient page.
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value from ``next_cursor`` in the response.
            before: Pagination cursor for the previous page. Provide the value from ``previous_cursor`` in the response.
                An empty page past the last recipient has no ``previous_cursor``; read the first page with no cursor.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated campaign recipients

        Raises:
            ApiError: Invalid campaign_id, filter, limit or cursor Unauthorized Missing ``campaigns:read`` scope
                Campaign not found Too many requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.list_campaign_recipients(
                account_id,
                campaign_id,
                status=status,
                bounce_classification=bounce_classification,
                limit=limit,
                after=after,
                before=before,
                request_options=request_options,
            ),
        )

    def list_campaigns(
        self,
        account_id: UUID,
        *,
        status: CampaignStatusOrStr | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PaginatedCampaignsResponse:
        """Returns a cursor-paginated list of the account's marketing campaigns, newest first. Each campaign is listed
        without its lists, content and issues; Get Campaign returns them.

        Args:
            account_id: Account ID
            status: Only campaigns in this status.
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value from ``next_cursor`` in the response.
            before: Pagination cursor for the previous page. Provide the value from ``previous_cursor`` in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated campaigns

        Raises:
            ApiError: Invalid status, limit or cursor Unauthorized Missing ``campaigns:read`` scope Too many requests
                Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.list_campaigns(
                account_id, status=status, limit=limit, after=after, before=before, request_options=request_options
            ),
        )

    def send_campaign(
        self,
        account_id: UUID,
        campaign_id: UUID,
        *,
        idempotency_key: str | None = None,
        body: SendCampaignRequest | SendCampaignRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CampaignSend:
        """Sends a draft campaign now, or at ``send_at``. A campaign with any issue is refused with the issues. The send
        then checks what would stop the campaign at its send time: its sender domain must still be verified and not
        paused, the account must be able to send, and its lists must have subscribed contacts. For a send at a later
        time, a block that a payment or the next billing period can clear is a warning instead of a refusal.

        The campaign moves to ``validating`` and goes through the same list validation and review as a send from the
        dashboard, which move it on from there. Read ``status`` and ``status_reason`` with Get Campaign. To change the
        send time, unschedule the campaign and send it again.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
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
            The send was accepted. The campaign is in ``validating``, as the send left it.

        Raises:
            ApiError: Invalid campaign_id, an invalid body or ``send_at``, a campaign with issues (with ``issues``), or
                a check of the send that failed. The message says what to fix, in the dashboard's words for the checks
                the dashboard shares. Unauthorized Missing ``campaigns:send`` scope Campaign not found Either the
                campaign's status does not allow the request (for most requests, the campaign is not a draft; for an
                unschedule, it is not validating or scheduled, or it has queued mail), or an execution with this
                idempotency key is still in progress. The in-progress case is identified only by ``Idempotent-Replayed:
                false`` plus a positive integer ``Retry-After``; retry it after that many seconds with the same key. A
                new status conflict has neither header; a stored replay of one has ``Idempotent-Replayed: true`` (a test
                send's status conflict is not stored, so it is never replayed). The message is not a stable
                discriminator. Idempotency key was already used with a different HTTP method, resolved request path, or
                request body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Too many
                requests Internal server error ``error`` is ``CampaignNotReady | ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.send_campaign(
                account_id, campaign_id, idempotency_key=idempotency_key, body=body, request_options=request_options
            ),
        )

    def test_campaign(
        self,
        account_id: UUID,
        campaign_id: UUID,
        body: TestCampaignRequest | TestCampaignRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CampaignTest:
        """Sends a test of a draft campaign to up to 5 addresses. Each address gets the design with placeholders for the
        contact's fields; its links lead to a contact that does not exist. A campaign with any issue but
        ``unsubscribe_link_missing`` is refused with the issues.

        An account can send 50 test emails per day (UTC), counted per address, from the API and the dashboard together.
        An address the mail server refused still counts; a test that sent nothing (502) does not.

        With an ``Idempotency-Key``, a 2xx answer is stored and replayed, so a retry with the same key sends nothing
        again. Unlike other operations, a 4xx answer is not stored: it releases the key, so a retry with the same key,
        for example after the daily limit resets, is answered afresh.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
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
            What the test send did. With ``result_unknown``, the test may have gone out.

        Raises:
            ApiError: Invalid campaign_id, an invalid body or address, no address or more than 5, a campaign with issues
                (with ``issues``), a sender domain that is paused or no longer verified, an account that cannot send, or
                a test the template check refuses, in which case nothing is sent: content that cannot be rendered with a
                recipient's values, a call to ``random``, ``randrange``, ``lipsum`` or ``now``, ``namespace``, a work,
                output, memory or time limit, or an address the check cannot read (``<email>: the message could not be
                rendered: <reason>``, or without ``<email>: `` when no recipient had started rendering) Unauthorized
                Missing ``campaigns:send`` scope Campaign not found Either the campaign's status does not allow the
                request (for most requests, the campaign is not a draft; for an unschedule, it is not validating or
                scheduled, or it has queued mail), or an execution with this idempotency key is still in progress. The
                in-progress case is identified only by ``Idempotent-Replayed: false`` plus a positive integer
                ``Retry-After``; retry it after that many seconds with the same key. A new status conflict has neither
                header; a stored replay of one has ``Idempotent-Replayed: true`` (a test send's status conflict is not
                stored, so it is never replayed). The message is not a stable discriminator. Idempotency key was already
                used with a different HTTP method, resolved request path, or request body. This response includes
                neither ``Idempotent-Replayed`` nor ``Retry-After``. Too many requests, or the account's daily limit of
                50 test emails is reached (``daily test send limit reached``). Neither is stored, so a retry may use the
                same ``Idempotency-Key``. Internal server error The mail server could not take the test, and nothing was
                sent. Retry, with the same ``Idempotency-Key`` if you sent one. Every message is checked with the
                template engine before it is sent, and the check could not run right now: the service was busy, or the
                engine failed. Nothing was sent and nothing is known to be wrong with the message. Send it again after
                ``Retry-After`` seconds; on an operation that takes an ``Idempotency-Key``, send it with the same key.
                ``error`` is ``CampaignNotReady | ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.test_campaign(
                account_id, campaign_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def unschedule_campaign(
        self,
        account_id: UUID,
        campaign_id: UUID,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Campaign:
        """Returns a ``validating`` or ``scheduled`` campaign to ``draft``: it cancels the list validation that runs, or
        the scheduled send. A campaign that has queued mail, or that is in any other status, cannot be unscheduled. The
        request takes no body.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
            idempotency_key: Optional idempotency key for safe request retries. Must be a unique string for each logical
                request. An identical request with a completed stored outcome returns the original status and body. An
                in-progress execution returns 409, a changed method/path/body returns 422, and a released 5xx execution
                may run again. Keys for non-secret responses expire after 24 hours. API-key create responses include a
                one-time ``secret_key``, so successful encrypted replay responses for those operations expire after 5
                minutes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The campaign, back in ``draft``

        Raises:
            ApiError: Invalid campaign_id, or a body that is not an empty JSON object Unauthorized Missing
                ``campaigns:send`` scope Campaign not found Either the campaign's status does not allow the request (for
                most requests, the campaign is not a draft; for an unschedule, it is not validating or scheduled, or it
                has queued mail), or an execution with this idempotency key is still in progress. The in-progress case
                is identified only by ``Idempotent-Replayed: false`` plus a positive integer ``Retry-After``; retry it
                after that many seconds with the same key. A new status conflict has neither header; a stored replay of
                one has ``Idempotent-Replayed: true`` (a test send's status conflict is not stored, so it is never
                replayed). The message is not a stable discriminator. Idempotency key was already used with a different
                HTTP method, resolved request path, or request body. This response includes neither
                ``Idempotent-Replayed`` nor ``Retry-After``. Too many requests Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.unschedule_campaign(
                account_id, campaign_id, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def update_campaign(
        self,
        account_id: UUID,
        campaign_id: UUID,
        body: UpdateCampaignRequest | UpdateCampaignRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Campaign:
        """Changes a draft campaign. A field the request leaves out is neither changed nor checked, and ``null`` clears
        ``subject``, ``preheader``, ``from`` and ``reply_to``. A campaign that is not a draft cannot be changed.

        The change waits for any other change of the same campaign, from the dashboard or the API, and a send that
        starts after it reads it. The design of a ``simple`` campaign can be changed only in the dashboard: send only
        ``content.text`` for one. Between this request and a dashboard editor open on the same campaign, the later
        design save wins.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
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
            Campaign updated

        Raises:
            ApiError: Invalid campaign_id, an invalid body or field, a list that does not exist, or a request with no
                changes. The message names the field and the problem. Unauthorized Missing ``campaigns:write`` scope
                Campaign not found Either the campaign's status does not allow the request (for most requests, the
                campaign is not a draft; for an unschedule, it is not validating or scheduled, or it has queued mail),
                or an execution with this idempotency key is still in progress. The in-progress case is identified only
                by ``Idempotent-Replayed: false`` plus a positive integer ``Retry-After``; retry it after that many
                seconds with the same key. A new status conflict has neither header; a stored replay of one has
                ``Idempotent-Replayed: true`` (a test send's status conflict is not stored, so it is never replayed).
                The message is not a stable discriminator. Idempotency key was already used with a different HTTP
                method, resolved request path, or request body. This response includes neither ``Idempotent-Replayed``
                nor ``Retry-After``. Too many requests Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_campaign(
                account_id, campaign_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> CampaignsWithRawResponse:
        return self._with_raw_response


class AsyncCampaigns:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCampaignsWithRawResponse(client, server, auth)

    async def create_campaign(
        self,
        account_id: UUID,
        body: CreateCampaignRequest | CreateCampaignRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Campaign:
        """Creates a draft marketing campaign. Every field but ``name`` is optional and can be set later with Update
        Campaign; the campaign answers its ``issues`` until it is ready to send.

        The design comes from ``content`` (``content.mjml`` makes an ``advanced`` design and ``content.html`` an
        ``html`` one), from an ``editor`` alone (an empty design the dashboard's editor opens), or from a campaign
        template named by ``template_id``, which the campaign copies. MJML is compiled in strict mode, and HTML must use
        full ``https://`` URLs for its images and stylesheets: the API cannot upload files.

        The subject, preview text, sender and reply-to are checked by the rules of the dashboard, and their refusals use
        the dashboard's sentences.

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
            Campaign created

        Raises:
            ApiError: Invalid request: the body or a field, a list or campaign template that does not exist. The message
                names the field and the problem. Unauthorized Missing ``campaigns:write`` scope Request in progress.
                This response always includes ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``.
                Clients must use that header tuple, not the human-readable message, to distinguish this retryable
                idempotency state from other HTTP 409s. Idempotency key was already used with a different HTTP method,
                resolved request path, or request body. This response includes neither ``Idempotent-Replayed`` nor
                ``Retry-After``. Too many requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.create_campaign(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def delete_campaign(
        self, account_id: UUID, campaign_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Deletes a draft campaign with its design and its list choices. A campaign that is not a draft cannot be
        deleted, and a second delete answers 404.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Campaign deleted

        Raises:
            ApiError: Invalid campaign_id Unauthorized Missing ``campaigns:delete`` scope Campaign not found The
                campaign is not a draft Too many requests Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_campaign(account_id, campaign_id, request_options=request_options)
        )

    async def duplicate_campaign(
        self,
        account_id: UUID,
        campaign_id: UUID,
        *,
        idempotency_key: str | None = None,
        body: DuplicateCampaignRequest | DuplicateCampaignRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Campaign:
        """Makes a new draft from a campaign in any status: a copy of its design, its subject, preview text, sender and
        reply-to address, and its lists that still exist, in the same order. The copy's design is its own.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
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
            Campaign duplicated

        Raises:
            ApiError: Invalid campaign_id, or an invalid body or name Unauthorized Missing ``campaigns:write`` scope
                Campaign not found Request in progress. This response always includes ``Idempotent-Replayed: false`` and
                a positive integer ``Retry-After``. Clients must use that header tuple, not the human-readable message,
                to distinguish this retryable idempotency state from other HTTP 409s. Idempotency key was already used
                with a different HTTP method, resolved request path, or request body. This response includes neither
                ``Idempotent-Replayed`` nor ``Retry-After``. Too many requests Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.duplicate_campaign(
                account_id, campaign_id, idempotency_key=idempotency_key, body=body, request_options=request_options
            ),
        )

    async def get_campaign(
        self, account_id: UUID, campaign_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Campaign:
        """Returns one of the account's campaigns with its lists, its content and, for a draft, the issues that keep it
        from being sent.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Campaign

        Raises:
            ApiError: Invalid campaign_id Unauthorized Missing ``campaigns:read`` scope Campaign not found Too many
                requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_campaign(account_id, campaign_id, request_options=request_options)
        )

    async def get_campaign_stats(
        self, account_id: UUID, campaign_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CampaignStats:
        """Returns the numbers of a campaign: its live counters, its stored report and the rates from both, the numbers
        the dashboard's report shows. The stored report is recounted from time to time; a request that finds it missing
        or old asks for a recount and answers what is stored.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Campaign stats

        Raises:
            ApiError: Invalid campaign_id Unauthorized Missing ``campaigns:read`` scope Campaign not found Too many
                requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_campaign_stats(account_id, campaign_id, request_options=request_options)
        )

    async def list_campaign_recipients(
        self,
        account_id: UUID,
        campaign_id: UUID,
        *,
        status: str | None = None,
        bounce_classification: str | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PaginatedCampaignRecipientsResponse:
        """Returns a cursor-paginated list of a campaign's recipients in one status or with one bounce classification,
        by contact ID, the highest first. Send exactly one of ``status`` and ``bounce_classification``.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
            status: A status as a key of the stats' ``by_status`` names it, such as ``Queued``, ``Delivered`` or
                ``Administratively Bounced``.
            bounce_classification: A key of the stats' ``by_bounce_classification``, except ``Unknown``, which has no
                recipient page.
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value from ``next_cursor`` in the response.
            before: Pagination cursor for the previous page. Provide the value from ``previous_cursor`` in the response.
                An empty page past the last recipient has no ``previous_cursor``; read the first page with no cursor.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated campaign recipients

        Raises:
            ApiError: Invalid campaign_id, filter, limit or cursor Unauthorized Missing ``campaigns:read`` scope
                Campaign not found Too many requests Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.list_campaign_recipients(
                account_id,
                campaign_id,
                status=status,
                bounce_classification=bounce_classification,
                limit=limit,
                after=after,
                before=before,
                request_options=request_options,
            ),
        )

    async def list_campaigns(
        self,
        account_id: UUID,
        *,
        status: CampaignStatusOrStr | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PaginatedCampaignsResponse:
        """Returns a cursor-paginated list of the account's marketing campaigns, newest first. Each campaign is listed
        without its lists, content and issues; Get Campaign returns them.

        Args:
            account_id: Account ID
            status: Only campaigns in this status.
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value from ``next_cursor`` in the response.
            before: Pagination cursor for the previous page. Provide the value from ``previous_cursor`` in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated campaigns

        Raises:
            ApiError: Invalid status, limit or cursor Unauthorized Missing ``campaigns:read`` scope Too many requests
                Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.list_campaigns(
                account_id, status=status, limit=limit, after=after, before=before, request_options=request_options
            ),
        )

    async def send_campaign(
        self,
        account_id: UUID,
        campaign_id: UUID,
        *,
        idempotency_key: str | None = None,
        body: SendCampaignRequest | SendCampaignRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CampaignSend:
        """Sends a draft campaign now, or at ``send_at``. A campaign with any issue is refused with the issues. The send
        then checks what would stop the campaign at its send time: its sender domain must still be verified and not
        paused, the account must be able to send, and its lists must have subscribed contacts. For a send at a later
        time, a block that a payment or the next billing period can clear is a warning instead of a refusal.

        The campaign moves to ``validating`` and goes through the same list validation and review as a send from the
        dashboard, which move it on from there. Read ``status`` and ``status_reason`` with Get Campaign. To change the
        send time, unschedule the campaign and send it again.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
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
            The send was accepted. The campaign is in ``validating``, as the send left it.

        Raises:
            ApiError: Invalid campaign_id, an invalid body or ``send_at``, a campaign with issues (with ``issues``), or
                a check of the send that failed. The message says what to fix, in the dashboard's words for the checks
                the dashboard shares. Unauthorized Missing ``campaigns:send`` scope Campaign not found Either the
                campaign's status does not allow the request (for most requests, the campaign is not a draft; for an
                unschedule, it is not validating or scheduled, or it has queued mail), or an execution with this
                idempotency key is still in progress. The in-progress case is identified only by ``Idempotent-Replayed:
                false`` plus a positive integer ``Retry-After``; retry it after that many seconds with the same key. A
                new status conflict has neither header; a stored replay of one has ``Idempotent-Replayed: true`` (a test
                send's status conflict is not stored, so it is never replayed). The message is not a stable
                discriminator. Idempotency key was already used with a different HTTP method, resolved request path, or
                request body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Too many
                requests Internal server error ``error`` is ``CampaignNotReady | ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.send_campaign(
                account_id, campaign_id, idempotency_key=idempotency_key, body=body, request_options=request_options
            ),
        )

    async def test_campaign(
        self,
        account_id: UUID,
        campaign_id: UUID,
        body: TestCampaignRequest | TestCampaignRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CampaignTest:
        """Sends a test of a draft campaign to up to 5 addresses. Each address gets the design with placeholders for the
        contact's fields; its links lead to a contact that does not exist. A campaign with any issue but
        ``unsubscribe_link_missing`` is refused with the issues.

        An account can send 50 test emails per day (UTC), counted per address, from the API and the dashboard together.
        An address the mail server refused still counts; a test that sent nothing (502) does not.

        With an ``Idempotency-Key``, a 2xx answer is stored and replayed, so a retry with the same key sends nothing
        again. Unlike other operations, a 4xx answer is not stored: it releases the key, so a retry with the same key,
        for example after the daily limit resets, is answered afresh.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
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
            What the test send did. With ``result_unknown``, the test may have gone out.

        Raises:
            ApiError: Invalid campaign_id, an invalid body or address, no address or more than 5, a campaign with issues
                (with ``issues``), a sender domain that is paused or no longer verified, an account that cannot send, or
                a test the template check refuses, in which case nothing is sent: content that cannot be rendered with a
                recipient's values, a call to ``random``, ``randrange``, ``lipsum`` or ``now``, ``namespace``, a work,
                output, memory or time limit, or an address the check cannot read (``<email>: the message could not be
                rendered: <reason>``, or without ``<email>: `` when no recipient had started rendering) Unauthorized
                Missing ``campaigns:send`` scope Campaign not found Either the campaign's status does not allow the
                request (for most requests, the campaign is not a draft; for an unschedule, it is not validating or
                scheduled, or it has queued mail), or an execution with this idempotency key is still in progress. The
                in-progress case is identified only by ``Idempotent-Replayed: false`` plus a positive integer
                ``Retry-After``; retry it after that many seconds with the same key. A new status conflict has neither
                header; a stored replay of one has ``Idempotent-Replayed: true`` (a test send's status conflict is not
                stored, so it is never replayed). The message is not a stable discriminator. Idempotency key was already
                used with a different HTTP method, resolved request path, or request body. This response includes
                neither ``Idempotent-Replayed`` nor ``Retry-After``. Too many requests, or the account's daily limit of
                50 test emails is reached (``daily test send limit reached``). Neither is stored, so a retry may use the
                same ``Idempotency-Key``. Internal server error The mail server could not take the test, and nothing was
                sent. Retry, with the same ``Idempotency-Key`` if you sent one. Every message is checked with the
                template engine before it is sent, and the check could not run right now: the service was busy, or the
                engine failed. Nothing was sent and nothing is known to be wrong with the message. Send it again after
                ``Retry-After`` seconds; on an operation that takes an ``Idempotency-Key``, send it with the same key.
                ``error`` is ``CampaignNotReady | ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.test_campaign(
                account_id, campaign_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def unschedule_campaign(
        self,
        account_id: UUID,
        campaign_id: UUID,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Campaign:
        """Returns a ``validating`` or ``scheduled`` campaign to ``draft``: it cancels the list validation that runs, or
        the scheduled send. A campaign that has queued mail, or that is in any other status, cannot be unscheduled. The
        request takes no body.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
            idempotency_key: Optional idempotency key for safe request retries. Must be a unique string for each logical
                request. An identical request with a completed stored outcome returns the original status and body. An
                in-progress execution returns 409, a changed method/path/body returns 422, and a released 5xx execution
                may run again. Keys for non-secret responses expire after 24 hours. API-key create responses include a
                one-time ``secret_key``, so successful encrypted replay responses for those operations expire after 5
                minutes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The campaign, back in ``draft``

        Raises:
            ApiError: Invalid campaign_id, or a body that is not an empty JSON object Unauthorized Missing
                ``campaigns:send`` scope Campaign not found Either the campaign's status does not allow the request (for
                most requests, the campaign is not a draft; for an unschedule, it is not validating or scheduled, or it
                has queued mail), or an execution with this idempotency key is still in progress. The in-progress case
                is identified only by ``Idempotent-Replayed: false`` plus a positive integer ``Retry-After``; retry it
                after that many seconds with the same key. A new status conflict has neither header; a stored replay of
                one has ``Idempotent-Replayed: true`` (a test send's status conflict is not stored, so it is never
                replayed). The message is not a stable discriminator. Idempotency key was already used with a different
                HTTP method, resolved request path, or request body. This response includes neither
                ``Idempotent-Replayed`` nor ``Retry-After``. Too many requests Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.unschedule_campaign(
                account_id, campaign_id, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def update_campaign(
        self,
        account_id: UUID,
        campaign_id: UUID,
        body: UpdateCampaignRequest | UpdateCampaignRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Campaign:
        """Changes a draft campaign. A field the request leaves out is neither changed nor checked, and ``null`` clears
        ``subject``, ``preheader``, ``from`` and ``reply_to``. A campaign that is not a draft cannot be changed.

        The change waits for any other change of the same campaign, from the dashboard or the API, and a send that
        starts after it reads it. The design of a ``simple`` campaign can be changed only in the dashboard: send only
        ``content.text`` for one. Between this request and a dashboard editor open on the same campaign, the later
        design save wins.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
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
            Campaign updated

        Raises:
            ApiError: Invalid campaign_id, an invalid body or field, a list that does not exist, or a request with no
                changes. The message names the field and the problem. Unauthorized Missing ``campaigns:write`` scope
                Campaign not found Either the campaign's status does not allow the request (for most requests, the
                campaign is not a draft; for an unschedule, it is not validating or scheduled, or it has queued mail),
                or an execution with this idempotency key is still in progress. The in-progress case is identified only
                by ``Idempotent-Replayed: false`` plus a positive integer ``Retry-After``; retry it after that many
                seconds with the same key. A new status conflict has neither header; a stored replay of one has
                ``Idempotent-Replayed: true`` (a test send's status conflict is not stored, so it is never replayed).
                The message is not a stable discriminator. Idempotency key was already used with a different HTTP
                method, resolved request path, or request body. This response includes neither ``Idempotent-Replayed``
                nor ``Retry-After``. Too many requests Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_campaign(
                account_id, campaign_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCampaignsWithRawResponse:
        return self._with_raw_response


class CampaignsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_campaign(
        self,
        account_id: UUID,
        body: CreateCampaignRequest | CreateCampaignRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Campaign, CreateCampaignErrorBody]:
        """Creates a draft marketing campaign. Every field but ``name`` is optional and can be set later with Update
        Campaign; the campaign answers its ``issues`` until it is ready to send.

        The design comes from ``content`` (``content.mjml`` makes an ``advanced`` design and ``content.html`` an
        ``html`` one), from an ``editor`` alone (an empty design the dashboard's editor opens), or from a campaign
        template named by ``template_id``, which the campaign copies. MJML is compiled in strict mode, and HTML must use
        full ``https://`` URLs for its images and stylesheets: the API cannot upload files.

        The subject, preview text, sender and reply-to are checked by the rules of the dashboard, and their refusals use
        the dashboard's sentences.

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
            url_template=self._server.default("/v2/accounts/{account_id}/campaigns"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateCampaignRequest | CreateCampaignRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Campaign],
            error_mapper=create_campaign_error_mapper,
            request_options=request_options,
        )

    def delete_campaign(
        self, account_id: UUID, campaign_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteCampaignErrorBody]:
        """Deletes a draft campaign with its design and its list choices. A campaign that is not a draft cannot be
        deleted, and a second delete answers 404.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/campaigns/{campaign_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("campaign_id", campaign_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SuccessResponse],
            error_mapper=delete_campaign_error_mapper,
            request_options=request_options,
        )

    def duplicate_campaign(
        self,
        account_id: UUID,
        campaign_id: UUID,
        *,
        idempotency_key: str | None = None,
        body: DuplicateCampaignRequest | DuplicateCampaignRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Campaign, DuplicateCampaignErrorBody]:
        """Makes a new draft from a campaign in any status: a copy of its design, its subject, preview text, sender and
        reply-to address, and its lists that still exist, in the same order. The copy's design is its own.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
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
            url_template=self._server.default("/v2/accounts/{account_id}/campaigns/{campaign_id}/duplicate"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("campaign_id", campaign_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[DuplicateCampaignRequest | DuplicateCampaignRequestDict | None](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Campaign],
            error_mapper=duplicate_campaign_error_mapper,
            request_options=request_options,
        )

    def get_campaign(
        self, account_id: UUID, campaign_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Campaign, GetCampaignErrorBody]:
        """Returns one of the account's campaigns with its lists, its content and, for a draft, the issues that keep it
        from being sent.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/campaigns/{campaign_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("campaign_id", campaign_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Campaign],
            error_mapper=get_campaign_error_mapper,
            request_options=request_options,
        )

    def get_campaign_stats(
        self, account_id: UUID, campaign_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CampaignStats, GetCampaignStatsErrorBody]:
        """Returns the numbers of a campaign: its live counters, its stored report and the rates from both, the numbers
        the dashboard's report shows. The stored report is recounted from time to time; a request that finds it missing
        or old asks for a recount and answers what is stored.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/campaigns/{campaign_id}/stats"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("campaign_id", campaign_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[CampaignStats],
            error_mapper=get_campaign_stats_error_mapper,
            request_options=request_options,
        )

    def list_campaign_recipients(
        self,
        account_id: UUID,
        campaign_id: UUID,
        *,
        status: str | None = None,
        bounce_classification: str | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedCampaignRecipientsResponse, ListCampaignRecipientsErrorBody]:
        """Returns a cursor-paginated list of a campaign's recipients in one status or with one bounce classification,
        by contact ID, the highest first. Send exactly one of ``status`` and ``bounce_classification``.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
            status: A status as a key of the stats' ``by_status`` names it, such as ``Queued``, ``Delivered`` or
                ``Administratively Bounced``.
            bounce_classification: A key of the stats' ``by_bounce_classification``, except ``Unknown``, which has no
                recipient page.
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value from ``next_cursor`` in the response.
            before: Pagination cursor for the previous page. Provide the value from ``previous_cursor`` in the response.
                An empty page past the last recipient has no ``previous_cursor``; read the first page with no cursor.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/campaigns/{campaign_id}/recipients"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("campaign_id", campaign_id)],
            query_params=[
                param[str | None]("status", status),
                param[str | None]("bounce_classification", bounce_classification),
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[PaginatedCampaignRecipientsResponse],
            error_mapper=list_campaign_recipients_error_mapper,
            request_options=request_options,
        )

    def list_campaigns(
        self,
        account_id: UUID,
        *,
        status: CampaignStatusOrStr | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedCampaignsResponse, ListCampaignsErrorBody]:
        """Returns a cursor-paginated list of the account's marketing campaigns, newest first. Each campaign is listed
        without its lists, content and issues; Get Campaign returns them.

        Args:
            account_id: Account ID
            status: Only campaigns in this status.
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value from ``next_cursor`` in the response.
            before: Pagination cursor for the previous page. Provide the value from ``previous_cursor`` in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/campaigns"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[CampaignStatusOrStr | None]("status", status),
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[PaginatedCampaignsResponse],
            error_mapper=list_campaigns_error_mapper,
            request_options=request_options,
        )

    def send_campaign(
        self,
        account_id: UUID,
        campaign_id: UUID,
        *,
        idempotency_key: str | None = None,
        body: SendCampaignRequest | SendCampaignRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CampaignSend, SendCampaignErrorBody]:
        """Sends a draft campaign now, or at ``send_at``. A campaign with any issue is refused with the issues. The send
        then checks what would stop the campaign at its send time: its sender domain must still be verified and not
        paused, the account must be able to send, and its lists must have subscribed contacts. For a send at a later
        time, a block that a payment or the next billing period can clear is a warning instead of a refusal.

        The campaign moves to ``validating`` and goes through the same list validation and review as a send from the
        dashboard, which move it on from there. Read ``status`` and ``status_reason`` with Get Campaign. To change the
        send time, unschedule the campaign and send it again.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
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
            url_template=self._server.default("/v2/accounts/{account_id}/campaigns/{campaign_id}/send"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("campaign_id", campaign_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[SendCampaignRequest | SendCampaignRequestDict | None](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[CampaignSend],
            error_mapper=send_campaign_error_mapper,
            request_options=request_options,
        )

    def test_campaign(
        self,
        account_id: UUID,
        campaign_id: UUID,
        body: TestCampaignRequest | TestCampaignRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CampaignTest, TestCampaignErrorBody]:
        """Sends a test of a draft campaign to up to 5 addresses. Each address gets the design with placeholders for the
        contact's fields; its links lead to a contact that does not exist. A campaign with any issue but
        ``unsubscribe_link_missing`` is refused with the issues.

        An account can send 50 test emails per day (UTC), counted per address, from the API and the dashboard together.
        An address the mail server refused still counts; a test that sent nothing (502) does not.

        With an ``Idempotency-Key``, a 2xx answer is stored and replayed, so a retry with the same key sends nothing
        again. Unlike other operations, a 4xx answer is not stored: it releases the key, so a retry with the same key,
        for example after the daily limit resets, is answered afresh.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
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
            url_template=self._server.default("/v2/accounts/{account_id}/campaigns/{campaign_id}/test"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("campaign_id", campaign_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[TestCampaignRequest | TestCampaignRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[CampaignTest],
            error_mapper=test_campaign_error_mapper,
            request_options=request_options,
        )

    def unschedule_campaign(
        self,
        account_id: UUID,
        campaign_id: UUID,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Campaign, UnscheduleCampaignErrorBody]:
        """Returns a ``validating`` or ``scheduled`` campaign to ``draft``: it cancels the list validation that runs, or
        the scheduled send. A campaign that has queued mail, or that is in any other status, cannot be unscheduled. The
        request takes no body.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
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
            url_template=self._server.default("/v2/accounts/{account_id}/campaigns/{campaign_id}/unschedule"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("campaign_id", campaign_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Campaign],
            error_mapper=unschedule_campaign_error_mapper,
            request_options=request_options,
        )

    def update_campaign(
        self,
        account_id: UUID,
        campaign_id: UUID,
        body: UpdateCampaignRequest | UpdateCampaignRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Campaign, UpdateCampaignErrorBody]:
        """Changes a draft campaign. A field the request leaves out is neither changed nor checked, and ``null`` clears
        ``subject``, ``preheader``, ``from`` and ``reply_to``. A campaign that is not a draft cannot be changed.

        The change waits for any other change of the same campaign, from the dashboard or the API, and a send that
        starts after it reads it. The design of a ``simple`` campaign can be changed only in the dashboard: send only
        ``content.text`` for one. Between this request and a dashboard editor open on the same campaign, the later
        design save wins.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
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
            url_template=self._server.default("/v2/accounts/{account_id}/campaigns/{campaign_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("campaign_id", campaign_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[UpdateCampaignRequest | UpdateCampaignRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Campaign],
            error_mapper=update_campaign_error_mapper,
            request_options=request_options,
        )


class AsyncCampaignsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_campaign(
        self,
        account_id: UUID,
        body: CreateCampaignRequest | CreateCampaignRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Campaign, CreateCampaignErrorBody]:
        """Creates a draft marketing campaign. Every field but ``name`` is optional and can be set later with Update
        Campaign; the campaign answers its ``issues`` until it is ready to send.

        The design comes from ``content`` (``content.mjml`` makes an ``advanced`` design and ``content.html`` an
        ``html`` one), from an ``editor`` alone (an empty design the dashboard's editor opens), or from a campaign
        template named by ``template_id``, which the campaign copies. MJML is compiled in strict mode, and HTML must use
        full ``https://`` URLs for its images and stylesheets: the API cannot upload files.

        The subject, preview text, sender and reply-to are checked by the rules of the dashboard, and their refusals use
        the dashboard's sentences.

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
            url_template=self._server.default("/v2/accounts/{account_id}/campaigns"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateCampaignRequest | CreateCampaignRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Campaign],
            error_mapper=create_campaign_error_mapper,
            request_options=request_options,
        )

    async def delete_campaign(
        self, account_id: UUID, campaign_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteCampaignErrorBody]:
        """Deletes a draft campaign with its design and its list choices. A campaign that is not a draft cannot be
        deleted, and a second delete answers 404.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/campaigns/{campaign_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("campaign_id", campaign_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SuccessResponse],
            error_mapper=delete_campaign_error_mapper,
            request_options=request_options,
        )

    async def duplicate_campaign(
        self,
        account_id: UUID,
        campaign_id: UUID,
        *,
        idempotency_key: str | None = None,
        body: DuplicateCampaignRequest | DuplicateCampaignRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Campaign, DuplicateCampaignErrorBody]:
        """Makes a new draft from a campaign in any status: a copy of its design, its subject, preview text, sender and
        reply-to address, and its lists that still exist, in the same order. The copy's design is its own.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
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
            url_template=self._server.default("/v2/accounts/{account_id}/campaigns/{campaign_id}/duplicate"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("campaign_id", campaign_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[DuplicateCampaignRequest | DuplicateCampaignRequestDict | None](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Campaign],
            error_mapper=duplicate_campaign_error_mapper,
            request_options=request_options,
        )

    async def get_campaign(
        self, account_id: UUID, campaign_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Campaign, GetCampaignErrorBody]:
        """Returns one of the account's campaigns with its lists, its content and, for a draft, the issues that keep it
        from being sent.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/campaigns/{campaign_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("campaign_id", campaign_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Campaign],
            error_mapper=get_campaign_error_mapper,
            request_options=request_options,
        )

    async def get_campaign_stats(
        self, account_id: UUID, campaign_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CampaignStats, GetCampaignStatsErrorBody]:
        """Returns the numbers of a campaign: its live counters, its stored report and the rates from both, the numbers
        the dashboard's report shows. The stored report is recounted from time to time; a request that finds it missing
        or old asks for a recount and answers what is stored.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/campaigns/{campaign_id}/stats"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("campaign_id", campaign_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[CampaignStats],
            error_mapper=get_campaign_stats_error_mapper,
            request_options=request_options,
        )

    async def list_campaign_recipients(
        self,
        account_id: UUID,
        campaign_id: UUID,
        *,
        status: str | None = None,
        bounce_classification: str | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedCampaignRecipientsResponse, ListCampaignRecipientsErrorBody]:
        """Returns a cursor-paginated list of a campaign's recipients in one status or with one bounce classification,
        by contact ID, the highest first. Send exactly one of ``status`` and ``bounce_classification``.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
            status: A status as a key of the stats' ``by_status`` names it, such as ``Queued``, ``Delivered`` or
                ``Administratively Bounced``.
            bounce_classification: A key of the stats' ``by_bounce_classification``, except ``Unknown``, which has no
                recipient page.
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value from ``next_cursor`` in the response.
            before: Pagination cursor for the previous page. Provide the value from ``previous_cursor`` in the response.
                An empty page past the last recipient has no ``previous_cursor``; read the first page with no cursor.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/campaigns/{campaign_id}/recipients"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("campaign_id", campaign_id)],
            query_params=[
                param[str | None]("status", status),
                param[str | None]("bounce_classification", bounce_classification),
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[PaginatedCampaignRecipientsResponse],
            error_mapper=list_campaign_recipients_error_mapper,
            request_options=request_options,
        )

    async def list_campaigns(
        self,
        account_id: UUID,
        *,
        status: CampaignStatusOrStr | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedCampaignsResponse, ListCampaignsErrorBody]:
        """Returns a cursor-paginated list of the account's marketing campaigns, newest first. Each campaign is listed
        without its lists, content and issues; Get Campaign returns them.

        Args:
            account_id: Account ID
            status: Only campaigns in this status.
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value from ``next_cursor`` in the response.
            before: Pagination cursor for the previous page. Provide the value from ``previous_cursor`` in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/campaigns"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[CampaignStatusOrStr | None]("status", status),
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[PaginatedCampaignsResponse],
            error_mapper=list_campaigns_error_mapper,
            request_options=request_options,
        )

    async def send_campaign(
        self,
        account_id: UUID,
        campaign_id: UUID,
        *,
        idempotency_key: str | None = None,
        body: SendCampaignRequest | SendCampaignRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CampaignSend, SendCampaignErrorBody]:
        """Sends a draft campaign now, or at ``send_at``. A campaign with any issue is refused with the issues. The send
        then checks what would stop the campaign at its send time: its sender domain must still be verified and not
        paused, the account must be able to send, and its lists must have subscribed contacts. For a send at a later
        time, a block that a payment or the next billing period can clear is a warning instead of a refusal.

        The campaign moves to ``validating`` and goes through the same list validation and review as a send from the
        dashboard, which move it on from there. Read ``status`` and ``status_reason`` with Get Campaign. To change the
        send time, unschedule the campaign and send it again.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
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
            url_template=self._server.default("/v2/accounts/{account_id}/campaigns/{campaign_id}/send"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("campaign_id", campaign_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[SendCampaignRequest | SendCampaignRequestDict | None](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[CampaignSend],
            error_mapper=send_campaign_error_mapper,
            request_options=request_options,
        )

    async def test_campaign(
        self,
        account_id: UUID,
        campaign_id: UUID,
        body: TestCampaignRequest | TestCampaignRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CampaignTest, TestCampaignErrorBody]:
        """Sends a test of a draft campaign to up to 5 addresses. Each address gets the design with placeholders for the
        contact's fields; its links lead to a contact that does not exist. A campaign with any issue but
        ``unsubscribe_link_missing`` is refused with the issues.

        An account can send 50 test emails per day (UTC), counted per address, from the API and the dashboard together.
        An address the mail server refused still counts; a test that sent nothing (502) does not.

        With an ``Idempotency-Key``, a 2xx answer is stored and replayed, so a retry with the same key sends nothing
        again. Unlike other operations, a 4xx answer is not stored: it releases the key, so a retry with the same key,
        for example after the daily limit resets, is answered afresh.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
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
            url_template=self._server.default("/v2/accounts/{account_id}/campaigns/{campaign_id}/test"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("campaign_id", campaign_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[TestCampaignRequest | TestCampaignRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[CampaignTest],
            error_mapper=test_campaign_error_mapper,
            request_options=request_options,
        )

    async def unschedule_campaign(
        self,
        account_id: UUID,
        campaign_id: UUID,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Campaign, UnscheduleCampaignErrorBody]:
        """Returns a ``validating`` or ``scheduled`` campaign to ``draft``: it cancels the list validation that runs, or
        the scheduled send. A campaign that has queued mail, or that is in any other status, cannot be unscheduled. The
        request takes no body.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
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
            url_template=self._server.default("/v2/accounts/{account_id}/campaigns/{campaign_id}/unschedule"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("campaign_id", campaign_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Campaign],
            error_mapper=unschedule_campaign_error_mapper,
            request_options=request_options,
        )

    async def update_campaign(
        self,
        account_id: UUID,
        campaign_id: UUID,
        body: UpdateCampaignRequest | UpdateCampaignRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Campaign, UpdateCampaignErrorBody]:
        """Changes a draft campaign. A field the request leaves out is neither changed nor checked, and ``null`` clears
        ``subject``, ``preheader``, ``from`` and ``reply_to``. A campaign that is not a draft cannot be changed.

        The change waits for any other change of the same campaign, from the dashboard or the API, and a send that
        starts after it reads it. The design of a ``simple`` campaign can be changed only in the dashboard: send only
        ``content.text`` for one. Between this request and a dashboard editor open on the same campaign, the later
        design save wins.

        Args:
            account_id: Account ID
            campaign_id: Campaign ID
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
            url_template=self._server.default("/v2/accounts/{account_id}/campaigns/{campaign_id}"),
            path_params=[param[UUID]("account_id", account_id), param[UUID]("campaign_id", campaign_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[UpdateCampaignRequest | UpdateCampaignRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Campaign],
            error_mapper=update_campaign_error_mapper,
            request_options=request_options,
        )
