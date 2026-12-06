from __future__ import annotations

from uuid import UUID, uuid4

from pydantic import EmailStr

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    AnySchemes,
    ApiResult,
    AsyncAnySchemes,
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
from ..errors.cancel_message_error import CancelMessageErrorBody, cancel_message_error_mapper
from ..errors.create_conversation_message_error import (
    CreateConversationMessageErrorBody,
    create_conversation_message_error_mapper,
)
from ..errors.create_message_error import CreateMessageErrorBody, create_message_error_mapper
from ..errors.create_template_message_error import CreateTemplateMessageErrorBody, create_template_message_error_mapper
from ..errors.get_message_error import GetMessageErrorBody, get_message_error_mapper
from ..errors.get_messages_error import GetMessagesErrorBody, get_messages_error_mapper
from ..models.create_conversation_message_request import (
    CreateConversationMessageRequest,
    CreateConversationMessageRequestDict,
)
from ..models.create_message_request import CreateMessageRequest, CreateMessageRequestDict
from ..models.create_message_response import CreateMessageResponse
from ..models.create_template_message_request import CreateTemplateMessageRequest, CreateTemplateMessageRequestDict
from ..models.message import Message
from ..models.paginated_messages_response import PaginatedMessagesResponse
from ..models.success_response import SuccessResponse
from ..server.server import Server


class Messages:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MessagesWithRawResponse(client, server, auth)

    def cancel_message(
        self, account_id: UUID, message_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Cancels a scheduled message. Access requires ``messages:cancel:all`` or a cancel role matching the message's
        sender domain.

        Args:
            account_id: Account ID
            message_id: Message API ID. Accepts the generated Message-ID returned by `Create Message
                <https://ahasend.com/docs/api-reference/messages/create-message>`__ or `Create Template Message
                <https://ahasend.com/docs/api-reference/messages/create-template-message>`__, for example
                ``<uuid@example.com>``, or the bare UUID portion.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Scheduled message is cancelled

        Raises:
            ApiError: Bad request Unauthorized Forbidden Message not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.cancel_message(account_id, message_id, request_options=request_options))

    def create_conversation_message(
        self,
        account_id: UUID,
        body: CreateConversationMessageRequest | CreateConversationMessageRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateMessageResponse:
        """Creates and sends a conversational message (with support for CC and BCC) to one or more recipients. This API
        does not support template substitutions, use Create Message instead if you need substitutions.

        **Validation Requirements:**
        - Either ``text_content`` or ``html_content`` is required
        - ``from.email`` must be from a domain you own with valid DNS records
        - ``retention.metadata`` must be between 1 and 30 days
        - ``retention.data`` must be between 0 and 30 days
        - If the ``reply_to`` parameter is provided, do not include ``reply-to`` in headers
        - If the ``cc`` parameter is provided, do not include ``cc`` in headers
        - ``message-id`` header will be ignored and automatically generated
        - header names must be visible ASCII with no space and no colon; an empty name, or one holding a space, a colon
            or a line break, is rejected
        - Schedule times must be in RFC3339 format
        - ``schedule.first_attempt`` must be in the future and within 7 days of the request
        - ``schedule.expires`` must be in the future and within 8 days of the request

        Authorization uses the domain in ``from.email``: either ``messages:send:all`` or the matching domain-specific
        send role is sufficient.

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
            Message created successfully

        Raises:
            ApiError: Bad request. Every message is checked before it is sent. A message is refused, and nothing of the
                request is sent, when its content cannot be rendered with a recipient's values, calls ``random``,
                ``randrange``, ``lipsum`` or ``now``, uses ``namespace``, passes a work, output, memory or time limit,
                or has a recipient address the check cannot read. The message is ``<email>: the message could not be
                rendered: <reason>``, or without ``<email>: `` when no recipient had started rendering. A refused
                request with an ``Idempotency-Key`` gets the same answer again for that key. Unauthorized Forbidden. For
                example, the API key cannot send from the domain, the account cannot send, or sending from the domain is
                paused. A sandbox message is accepted from a paused domain. Request in progress. This response always
                includes ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use that
                header tuple, not the human-readable message, to distinguish this retryable idempotency state from other
                HTTP 409s. Idempotency key was already used with a different HTTP method, resolved request path, or
                request body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Internal
                server error Every message is checked with the template engine before it is sent, and the check could
                not run right now: the service was busy, or the engine failed. Nothing was sent and nothing is known to
                be wrong with the message. Send it again after ``Retry-After`` seconds; on an operation that takes an
                ``Idempotency-Key``, send it with the same key. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.create_conversation_message(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def create_message(
        self,
        account_id: UUID,
        body: CreateMessageRequest | CreateMessageRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateMessageResponse:
        """Creates and sends a message to one or more recipients. This API cannot be used if you want to send a
        conversational/P2P message and set CC or BCC. Use Create Conversation Message instead.

        **Validation Requirements:**
        - Either ``text_content`` or ``html_content`` is required
        - ``from.email`` must be from a domain you own with valid DNS records
        - ``retention.metadata`` must be between 1 and 30 days
        - ``retention.data`` must be between 0 and 30 days
        - If ``reply_to`` is provided, do not include ``reply-to`` in headers
        - ``message-id`` header will be ignored and automatically generated
        - Schedule times must be in RFC3339 format
        - ``schedule.first_attempt`` must be in the future and within 7 days of the request
        - ``schedule.expires`` must be in the future and within 8 days of the request

        **Headers and subject:**
        - Header names must be visible ASCII with no space and no colon. An empty name, or one holding a space, a colon
            or a line break, is rejected.
        - A substitution value that a header uses must not contain a line break. Such a request is rejected, and the
            error names the recipient.
        - A ``{{ name }}`` in a subject that carries an emoji or an accented character is replaced before the message is
            built, for each recipient whose message carries substitutions. Such a subject is rejected when it holds
            template syntax other than ``{{ name }}``, when a substitution value holds ``{{``, ``{%`` or ``{#``, or when
            the subject and the values combine into template syntax. See ``subject``.

        Authorization uses the domain in ``from.email``: either ``messages:send:all`` or the matching domain-specific
        send role is sufficient.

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
            Message created successfully

        Raises:
            ApiError: Bad request. Every message is checked before it is sent. A message is refused, and nothing of the
                request is sent, when its content cannot be rendered with a recipient's values, calls ``random``,
                ``randrange``, ``lipsum`` or ``now``, uses ``namespace``, passes a work, output, memory or time limit,
                or has a recipient address the check cannot read. The message is ``<email>: the message could not be
                rendered: <reason>``, or without ``<email>: `` when no recipient had started rendering. A refused
                request with an ``Idempotency-Key`` gets the same answer again for that key. Unauthorized Forbidden. For
                example, the API key cannot send from the domain, the account cannot send, or sending from the domain is
                paused. A sandbox message is accepted from a paused domain. Request in progress. This response always
                includes ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use that
                header tuple, not the human-readable message, to distinguish this retryable idempotency state from other
                HTTP 409s. Idempotency key was already used with a different HTTP method, resolved request path, or
                request body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Internal
                server error Every message is checked with the template engine before it is sent, and the check could
                not run right now: the service was busy, or the engine failed. Nothing was sent and nothing is known to
                be wrong with the message. Send it again after ``Retry-After`` seconds; on an operation that takes an
                ``Idempotency-Key``, send it with the same key. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.create_message(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def create_template_message(
        self,
        account_id: UUID,
        body: CreateTemplateMessageRequest | CreateTemplateMessageRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateMessageResponse:
        """Sends a stored transactional template to one or more recipients. Each recipient gets a separate message. The
        template supplies the body. It also supplies the subject, the sender and the reply-to when the request does not
        give them. To send content that is not stored in a template, use Create Message. **The message:** The message
        has the template's HTML body, with the template's preview text added, and the template's text body. It has no
        AMP part. The message records the template: the message's ``template_id`` (Get Message) is the ID of this
        template. **Variables:** Values for the template's variables come only from each recipient's ``substitutions``.
        Every recipient must give a value for each required variable of the template (see ``variables`` on Get
        Template). If a recipient does not, the request is rejected with a 400 that names each recipient and the
        variables it does not give, and no message is sent. A value for a name that the template does not use is
        accepted. To fill a ``list`` variable, send an array; the template's ``variables`` show the fields each element
        needs. Your ``subject`` and ``headers`` resolve from the same values. A ``{{ name }}`` that has no value becomes
        empty. **Reserved variables:** The send supplies ``email`` for each recipient: the recipient's address. When the
        template's design uses ``unsubscribe_url``, the send also supplies it: a link made for each recipient. The
        message then carries ``List-Unsubscribe`` with that link and ``List-Unsubscribe-Post:
        List-Unsubscribe=One-Click``, so the unsubscribe button of a mail client works. That button suppresses the
        recipient for the sending domain at once. The link opens a confirmation page, and the suppression happens when
        the recipient confirms. A ``List-Unsubscribe`` or ``List-Unsubscribe-Post`` in your ``headers`` is dropped, in
        any letter case. When the design does not use ``unsubscribe_url``, no link is made and your headers are sent as
        you give them. A recipient's own value for a reserved variable is replaced. **Fields that are not accepted:**
        These fields at the top of the request are rejected with a 400. Any value except ``null`` is rejected, ``""``
        and ``{}`` included. - ``substitutions``: ``substitutions go on each recipient, not at the top of the request``
        - ``text_content``, ``html_content`` and ``amp_content``: `` is not accepted, the template supplies the body``,
            with the name of the field

        A request with more than one of them gets the error for the first in this list. These fields are checked as soon
        as the request body is read, before the rest of the request. **Sender:**
        - When the request has no ``from``, the message is sent from the template's default sender. When the template
            has no default sender, the request is rejected with a 400 ``from is required because the template has no
            default sender``. - A ``from`` given in the request is used even when the template has a default sender. It
            must have an ``email``, and it is checked as on Create Message. - The sender, the request's or the
            template's, must be from a domain you own with valid DNS records. - When the request has no ``reply_to`` and
            no ``reply-to`` in ``headers``, the template's reply-to is used. **Subject:**
        The request's ``subject`` is used when it holds more than spaces. If not, the template's published subject is
        used. When neither has a subject, the request is rejected with a 400 ``the template has no subject, publish one
        on the template page or pass subject``. **Headers and subject:**
        - Header names must be visible ASCII with no space and no colon. An empty name, or one holding a space, a colon
            or a line break, is rejected. - A substitution value that a header uses must not contain a line break. Such
            a request is rejected, and the error names the recipient. - A ``{{ name }}`` in a subject that carries an
            emoji or an accented character is replaced before the message is built, on every send.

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
            Message created successfully

        Raises:
            ApiError: Bad request. Every message is checked before it is sent. A message is refused, and nothing of the
                request is sent, when its content cannot be rendered with a recipient's values, calls ``random``,
                ``randrange``, ``lipsum`` or ``now``, uses ``namespace``, passes a work, output, memory or time limit,
                or has a recipient address the check cannot read. The message is ``<email>: the message could not be
                rendered: <reason>``, or without ``<email>: `` when no recipient had started rendering. A refused
                request with an ``Idempotency-Key`` gets the same answer again for that key. Unauthorized Forbidden. For
                example, the API key cannot send from the domain of the sender, the account cannot send, or sending from
                the domain is paused. A sandbox message is accepted from a paused domain. A request with no ``from`` is
                refused with ``this api key is not authorized to send messages`` when the API key cannot send from any
                domain. ``template not found``: ``template_id`` is not the ID of one of this account's transactional
                templates. A deleted template, a campaign design and a template of another account get this answer too.
                Request in progress. This response always includes ``Idempotent-Replayed: false`` and a positive integer
                ``Retry-After``. Clients must use that header tuple, not the human-readable message, to distinguish this
                retryable idempotency state from other HTTP 409s. Idempotency key was already used with a different HTTP
                method, resolved request path, or request body. This response includes neither ``Idempotent-Replayed``
                nor ``Retry-After``. Internal server error Every message is checked with the template engine before it
                is sent, and the check could not run right now: the service was busy, or the engine failed. Nothing was
                sent and nothing is known to be wrong with the message. Send it again after ``Retry-After`` seconds; on
                an operation that takes an ``Idempotency-Key``, send it with the same key. ``error`` is ``ErrorResponse
                | RawError``."""
        return unwrap(
            self._with_raw_response.create_template_message(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def get_message(
        self, account_id: UUID, message_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Message:
        """Returns the complete message by its ID, including raw content and parsed content structure. Access requires
        ``messages:read:all`` or a read role matching the message's sender domain.

        Args:
            account_id: Account ID
            message_id: Message API ID. Accepts the generated Message-ID returned by `Create Message
                <https://ahasend.com/docs/api-reference/messages/create-message>`__ or `Create Template Message
                <https://ahasend.com/docs/api-reference/messages/create-template-message>`__, for example
                ``<uuid@example.com>``, or the bare UUID portion.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Message details

        Raises:
            ApiError: Bad request Unauthorized Forbidden Message not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_message(account_id, message_id, request_options=request_options))

    def get_messages(
        self,
        account_id: UUID,
        *,
        status: str | None = None,
        sender: EmailStr | None = None,
        recipient: EmailStr | None = None,
        subject: str | None = None,
        message_id_header: str | None = None,
        tags: str | None = None,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PaginatedMessagesResponse:
        """Returns a list of message summaries for the account. Can be filtered by various parameters.

        ``messages:read:all`` can read across the account. Domain-scoped keys see only messages for domains authorized
        by their matching read roles.

        Args:
            account_id: Account ID
            status: Filter by comma-separated list of message statuses. Allowed values are: ``Received``, ``Delivered``,
                ``Opened``, ``Clicked``, ``Deferred``, ``Bounced``, ``Failed``, ``Suppressed``, ``Sandbox Delivered``,
                ``Sandbox Deferred``, ``Sandbox Failed``, ``Sandbox Bounced``, and ``Sandbox Suppressed``. Delivery and
                engagement statuses are cumulative: ``Delivered`` also matches messages currently marked ``Opened`` or
                ``Clicked``, and ``Opened`` also matches messages currently marked ``Clicked``.
            sender: Sender email address (must be from domain in API key scopes)
            recipient: Recipient email address
            subject: Filter by subject text
            message_id_header: Filter by message ID header (same ID returned by CreateMessage API)
            tags: Filter by comma-separated list of tags (max 20)
            from_time: Filter messages created after this time (RFC3339 format)
            to_time: Filter messages created before this time (RFC3339 format)
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of messages

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_messages(
                account_id,
                status=status,
                sender=sender,
                recipient=recipient,
                subject=subject,
                message_id_header=message_id_header,
                tags=tags,
                from_time=from_time,
                to_time=to_time,
                limit=limit,
                after=after,
                before=before,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> MessagesWithRawResponse:
        return self._with_raw_response


class AsyncMessages:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMessagesWithRawResponse(client, server, auth)

    async def cancel_message(
        self, account_id: UUID, message_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Cancels a scheduled message. Access requires ``messages:cancel:all`` or a cancel role matching the message's
        sender domain.

        Args:
            account_id: Account ID
            message_id: Message API ID. Accepts the generated Message-ID returned by `Create Message
                <https://ahasend.com/docs/api-reference/messages/create-message>`__ or `Create Template Message
                <https://ahasend.com/docs/api-reference/messages/create-template-message>`__, for example
                ``<uuid@example.com>``, or the bare UUID portion.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Scheduled message is cancelled

        Raises:
            ApiError: Bad request Unauthorized Forbidden Message not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_message(account_id, message_id, request_options=request_options)
        )

    async def create_conversation_message(
        self,
        account_id: UUID,
        body: CreateConversationMessageRequest | CreateConversationMessageRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateMessageResponse:
        """Creates and sends a conversational message (with support for CC and BCC) to one or more recipients. This API
        does not support template substitutions, use Create Message instead if you need substitutions.

        **Validation Requirements:**
        - Either ``text_content`` or ``html_content`` is required
        - ``from.email`` must be from a domain you own with valid DNS records
        - ``retention.metadata`` must be between 1 and 30 days
        - ``retention.data`` must be between 0 and 30 days
        - If the ``reply_to`` parameter is provided, do not include ``reply-to`` in headers
        - If the ``cc`` parameter is provided, do not include ``cc`` in headers
        - ``message-id`` header will be ignored and automatically generated
        - header names must be visible ASCII with no space and no colon; an empty name, or one holding a space, a colon
            or a line break, is rejected
        - Schedule times must be in RFC3339 format
        - ``schedule.first_attempt`` must be in the future and within 7 days of the request
        - ``schedule.expires`` must be in the future and within 8 days of the request

        Authorization uses the domain in ``from.email``: either ``messages:send:all`` or the matching domain-specific
        send role is sufficient.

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
            Message created successfully

        Raises:
            ApiError: Bad request. Every message is checked before it is sent. A message is refused, and nothing of the
                request is sent, when its content cannot be rendered with a recipient's values, calls ``random``,
                ``randrange``, ``lipsum`` or ``now``, uses ``namespace``, passes a work, output, memory or time limit,
                or has a recipient address the check cannot read. The message is ``<email>: the message could not be
                rendered: <reason>``, or without ``<email>: `` when no recipient had started rendering. A refused
                request with an ``Idempotency-Key`` gets the same answer again for that key. Unauthorized Forbidden. For
                example, the API key cannot send from the domain, the account cannot send, or sending from the domain is
                paused. A sandbox message is accepted from a paused domain. Request in progress. This response always
                includes ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use that
                header tuple, not the human-readable message, to distinguish this retryable idempotency state from other
                HTTP 409s. Idempotency key was already used with a different HTTP method, resolved request path, or
                request body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Internal
                server error Every message is checked with the template engine before it is sent, and the check could
                not run right now: the service was busy, or the engine failed. Nothing was sent and nothing is known to
                be wrong with the message. Send it again after ``Retry-After`` seconds; on an operation that takes an
                ``Idempotency-Key``, send it with the same key. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.create_conversation_message(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def create_message(
        self,
        account_id: UUID,
        body: CreateMessageRequest | CreateMessageRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateMessageResponse:
        """Creates and sends a message to one or more recipients. This API cannot be used if you want to send a
        conversational/P2P message and set CC or BCC. Use Create Conversation Message instead.

        **Validation Requirements:**
        - Either ``text_content`` or ``html_content`` is required
        - ``from.email`` must be from a domain you own with valid DNS records
        - ``retention.metadata`` must be between 1 and 30 days
        - ``retention.data`` must be between 0 and 30 days
        - If ``reply_to`` is provided, do not include ``reply-to`` in headers
        - ``message-id`` header will be ignored and automatically generated
        - Schedule times must be in RFC3339 format
        - ``schedule.first_attempt`` must be in the future and within 7 days of the request
        - ``schedule.expires`` must be in the future and within 8 days of the request

        **Headers and subject:**
        - Header names must be visible ASCII with no space and no colon. An empty name, or one holding a space, a colon
            or a line break, is rejected.
        - A substitution value that a header uses must not contain a line break. Such a request is rejected, and the
            error names the recipient.
        - A ``{{ name }}`` in a subject that carries an emoji or an accented character is replaced before the message is
            built, for each recipient whose message carries substitutions. Such a subject is rejected when it holds
            template syntax other than ``{{ name }}``, when a substitution value holds ``{{``, ``{%`` or ``{#``, or when
            the subject and the values combine into template syntax. See ``subject``.

        Authorization uses the domain in ``from.email``: either ``messages:send:all`` or the matching domain-specific
        send role is sufficient.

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
            Message created successfully

        Raises:
            ApiError: Bad request. Every message is checked before it is sent. A message is refused, and nothing of the
                request is sent, when its content cannot be rendered with a recipient's values, calls ``random``,
                ``randrange``, ``lipsum`` or ``now``, uses ``namespace``, passes a work, output, memory or time limit,
                or has a recipient address the check cannot read. The message is ``<email>: the message could not be
                rendered: <reason>``, or without ``<email>: `` when no recipient had started rendering. A refused
                request with an ``Idempotency-Key`` gets the same answer again for that key. Unauthorized Forbidden. For
                example, the API key cannot send from the domain, the account cannot send, or sending from the domain is
                paused. A sandbox message is accepted from a paused domain. Request in progress. This response always
                includes ``Idempotent-Replayed: false`` and a positive integer ``Retry-After``. Clients must use that
                header tuple, not the human-readable message, to distinguish this retryable idempotency state from other
                HTTP 409s. Idempotency key was already used with a different HTTP method, resolved request path, or
                request body. This response includes neither ``Idempotent-Replayed`` nor ``Retry-After``. Internal
                server error Every message is checked with the template engine before it is sent, and the check could
                not run right now: the service was busy, or the engine failed. Nothing was sent and nothing is known to
                be wrong with the message. Send it again after ``Retry-After`` seconds; on an operation that takes an
                ``Idempotency-Key``, send it with the same key. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.create_message(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def create_template_message(
        self,
        account_id: UUID,
        body: CreateTemplateMessageRequest | CreateTemplateMessageRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateMessageResponse:
        """Sends a stored transactional template to one or more recipients. Each recipient gets a separate message. The
        template supplies the body. It also supplies the subject, the sender and the reply-to when the request does not
        give them. To send content that is not stored in a template, use Create Message. **The message:** The message
        has the template's HTML body, with the template's preview text added, and the template's text body. It has no
        AMP part. The message records the template: the message's ``template_id`` (Get Message) is the ID of this
        template. **Variables:** Values for the template's variables come only from each recipient's ``substitutions``.
        Every recipient must give a value for each required variable of the template (see ``variables`` on Get
        Template). If a recipient does not, the request is rejected with a 400 that names each recipient and the
        variables it does not give, and no message is sent. A value for a name that the template does not use is
        accepted. To fill a ``list`` variable, send an array; the template's ``variables`` show the fields each element
        needs. Your ``subject`` and ``headers`` resolve from the same values. A ``{{ name }}`` that has no value becomes
        empty. **Reserved variables:** The send supplies ``email`` for each recipient: the recipient's address. When the
        template's design uses ``unsubscribe_url``, the send also supplies it: a link made for each recipient. The
        message then carries ``List-Unsubscribe`` with that link and ``List-Unsubscribe-Post:
        List-Unsubscribe=One-Click``, so the unsubscribe button of a mail client works. That button suppresses the
        recipient for the sending domain at once. The link opens a confirmation page, and the suppression happens when
        the recipient confirms. A ``List-Unsubscribe`` or ``List-Unsubscribe-Post`` in your ``headers`` is dropped, in
        any letter case. When the design does not use ``unsubscribe_url``, no link is made and your headers are sent as
        you give them. A recipient's own value for a reserved variable is replaced. **Fields that are not accepted:**
        These fields at the top of the request are rejected with a 400. Any value except ``null`` is rejected, ``""``
        and ``{}`` included. - ``substitutions``: ``substitutions go on each recipient, not at the top of the request``
        - ``text_content``, ``html_content`` and ``amp_content``: `` is not accepted, the template supplies the body``,
            with the name of the field

        A request with more than one of them gets the error for the first in this list. These fields are checked as soon
        as the request body is read, before the rest of the request. **Sender:**
        - When the request has no ``from``, the message is sent from the template's default sender. When the template
            has no default sender, the request is rejected with a 400 ``from is required because the template has no
            default sender``. - A ``from`` given in the request is used even when the template has a default sender. It
            must have an ``email``, and it is checked as on Create Message. - The sender, the request's or the
            template's, must be from a domain you own with valid DNS records. - When the request has no ``reply_to`` and
            no ``reply-to`` in ``headers``, the template's reply-to is used. **Subject:**
        The request's ``subject`` is used when it holds more than spaces. If not, the template's published subject is
        used. When neither has a subject, the request is rejected with a 400 ``the template has no subject, publish one
        on the template page or pass subject``. **Headers and subject:**
        - Header names must be visible ASCII with no space and no colon. An empty name, or one holding a space, a colon
            or a line break, is rejected. - A substitution value that a header uses must not contain a line break. Such
            a request is rejected, and the error names the recipient. - A ``{{ name }}`` in a subject that carries an
            emoji or an accented character is replaced before the message is built, on every send.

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
            Message created successfully

        Raises:
            ApiError: Bad request. Every message is checked before it is sent. A message is refused, and nothing of the
                request is sent, when its content cannot be rendered with a recipient's values, calls ``random``,
                ``randrange``, ``lipsum`` or ``now``, uses ``namespace``, passes a work, output, memory or time limit,
                or has a recipient address the check cannot read. The message is ``<email>: the message could not be
                rendered: <reason>``, or without ``<email>: `` when no recipient had started rendering. A refused
                request with an ``Idempotency-Key`` gets the same answer again for that key. Unauthorized Forbidden. For
                example, the API key cannot send from the domain of the sender, the account cannot send, or sending from
                the domain is paused. A sandbox message is accepted from a paused domain. A request with no ``from`` is
                refused with ``this api key is not authorized to send messages`` when the API key cannot send from any
                domain. ``template not found``: ``template_id`` is not the ID of one of this account's transactional
                templates. A deleted template, a campaign design and a template of another account get this answer too.
                Request in progress. This response always includes ``Idempotent-Replayed: false`` and a positive integer
                ``Retry-After``. Clients must use that header tuple, not the human-readable message, to distinguish this
                retryable idempotency state from other HTTP 409s. Idempotency key was already used with a different HTTP
                method, resolved request path, or request body. This response includes neither ``Idempotent-Replayed``
                nor ``Retry-After``. Internal server error Every message is checked with the template engine before it
                is sent, and the check could not run right now: the service was busy, or the engine failed. Nothing was
                sent and nothing is known to be wrong with the message. Send it again after ``Retry-After`` seconds; on
                an operation that takes an ``Idempotency-Key``, send it with the same key. ``error`` is ``ErrorResponse
                | RawError``."""
        return unwrap(
            await self._with_raw_response.create_template_message(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def get_message(
        self, account_id: UUID, message_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Message:
        """Returns the complete message by its ID, including raw content and parsed content structure. Access requires
        ``messages:read:all`` or a read role matching the message's sender domain.

        Args:
            account_id: Account ID
            message_id: Message API ID. Accepts the generated Message-ID returned by `Create Message
                <https://ahasend.com/docs/api-reference/messages/create-message>`__ or `Create Template Message
                <https://ahasend.com/docs/api-reference/messages/create-template-message>`__, for example
                ``<uuid@example.com>``, or the bare UUID portion.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Message details

        Raises:
            ApiError: Bad request Unauthorized Forbidden Message not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_message(account_id, message_id, request_options=request_options)
        )

    async def get_messages(
        self,
        account_id: UUID,
        *,
        status: str | None = None,
        sender: EmailStr | None = None,
        recipient: EmailStr | None = None,
        subject: str | None = None,
        message_id_header: str | None = None,
        tags: str | None = None,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PaginatedMessagesResponse:
        """Returns a list of message summaries for the account. Can be filtered by various parameters.

        ``messages:read:all`` can read across the account. Domain-scoped keys see only messages for domains authorized
        by their matching read roles.

        Args:
            account_id: Account ID
            status: Filter by comma-separated list of message statuses. Allowed values are: ``Received``, ``Delivered``,
                ``Opened``, ``Clicked``, ``Deferred``, ``Bounced``, ``Failed``, ``Suppressed``, ``Sandbox Delivered``,
                ``Sandbox Deferred``, ``Sandbox Failed``, ``Sandbox Bounced``, and ``Sandbox Suppressed``. Delivery and
                engagement statuses are cumulative: ``Delivered`` also matches messages currently marked ``Opened`` or
                ``Clicked``, and ``Opened`` also matches messages currently marked ``Clicked``.
            sender: Sender email address (must be from domain in API key scopes)
            recipient: Recipient email address
            subject: Filter by subject text
            message_id_header: Filter by message ID header (same ID returned by CreateMessage API)
            tags: Filter by comma-separated list of tags (max 20)
            from_time: Filter messages created after this time (RFC3339 format)
            to_time: Filter messages created before this time (RFC3339 format)
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of messages

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_messages(
                account_id,
                status=status,
                sender=sender,
                recipient=recipient,
                subject=subject,
                message_id_header=message_id_header,
                tags=tags,
                from_time=from_time,
                to_time=to_time,
                limit=limit,
                after=after,
                before=before,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMessagesWithRawResponse:
        return self._with_raw_response


class MessagesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_message(
        self, account_id: UUID, message_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, CancelMessageErrorBody]:
        """Cancels a scheduled message. Access requires ``messages:cancel:all`` or a cancel role matching the message's
        sender domain.

        Args:
            account_id: Account ID
            message_id: Message API ID. Accepts the generated Message-ID returned by `Create Message
                <https://ahasend.com/docs/api-reference/messages/create-message>`__ or `Create Template Message
                <https://ahasend.com/docs/api-reference/messages/create-template-message>`__, for example
                ``<uuid@example.com>``, or the bare UUID portion.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/messages/{message_id}/cancel"),
            path_params=[param[UUID]("account_id", account_id), param[str]("message_id", message_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[SuccessResponse],
            error_mapper=cancel_message_error_mapper,
            request_options=request_options,
        )

    def create_conversation_message(
        self,
        account_id: UUID,
        body: CreateConversationMessageRequest | CreateConversationMessageRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMessageResponse, CreateConversationMessageErrorBody]:
        """Creates and sends a conversational message (with support for CC and BCC) to one or more recipients. This API
        does not support template substitutions, use Create Message instead if you need substitutions.

        **Validation Requirements:**
        - Either ``text_content`` or ``html_content`` is required
        - ``from.email`` must be from a domain you own with valid DNS records
        - ``retention.metadata`` must be between 1 and 30 days
        - ``retention.data`` must be between 0 and 30 days
        - If the ``reply_to`` parameter is provided, do not include ``reply-to`` in headers
        - If the ``cc`` parameter is provided, do not include ``cc`` in headers
        - ``message-id`` header will be ignored and automatically generated
        - header names must be visible ASCII with no space and no colon; an empty name, or one holding a space, a colon
            or a line break, is rejected
        - Schedule times must be in RFC3339 format
        - ``schedule.first_attempt`` must be in the future and within 7 days of the request
        - ``schedule.expires`` must be in the future and within 8 days of the request

        Authorization uses the domain in ``from.email``: either ``messages:send:all`` or the matching domain-specific
        send role is sufficient.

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
            url_template=self._server.default("/v2/accounts/{account_id}/messages/conversation"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateConversationMessageRequest | CreateConversationMessageRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[CreateMessageResponse],
            error_mapper=create_conversation_message_error_mapper,
            request_options=request_options,
        )

    def create_message(
        self,
        account_id: UUID,
        body: CreateMessageRequest | CreateMessageRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMessageResponse, CreateMessageErrorBody]:
        """Creates and sends a message to one or more recipients. This API cannot be used if you want to send a
        conversational/P2P message and set CC or BCC. Use Create Conversation Message instead.

        **Validation Requirements:**
        - Either ``text_content`` or ``html_content`` is required
        - ``from.email`` must be from a domain you own with valid DNS records
        - ``retention.metadata`` must be between 1 and 30 days
        - ``retention.data`` must be between 0 and 30 days
        - If ``reply_to`` is provided, do not include ``reply-to`` in headers
        - ``message-id`` header will be ignored and automatically generated
        - Schedule times must be in RFC3339 format
        - ``schedule.first_attempt`` must be in the future and within 7 days of the request
        - ``schedule.expires`` must be in the future and within 8 days of the request

        **Headers and subject:**
        - Header names must be visible ASCII with no space and no colon. An empty name, or one holding a space, a colon
            or a line break, is rejected.
        - A substitution value that a header uses must not contain a line break. Such a request is rejected, and the
            error names the recipient.
        - A ``{{ name }}`` in a subject that carries an emoji or an accented character is replaced before the message is
            built, for each recipient whose message carries substitutions. Such a subject is rejected when it holds
            template syntax other than ``{{ name }}``, when a substitution value holds ``{{``, ``{%`` or ``{#``, or when
            the subject and the values combine into template syntax. See ``subject``.

        Authorization uses the domain in ``from.email``: either ``messages:send:all`` or the matching domain-specific
        send role is sufficient.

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
            url_template=self._server.default("/v2/accounts/{account_id}/messages"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateMessageRequest | CreateMessageRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[CreateMessageResponse],
            error_mapper=create_message_error_mapper,
            request_options=request_options,
        )

    def create_template_message(
        self,
        account_id: UUID,
        body: CreateTemplateMessageRequest | CreateTemplateMessageRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMessageResponse, CreateTemplateMessageErrorBody]:
        """Sends a stored transactional template to one or more recipients. Each recipient gets a separate message. The
        template supplies the body. It also supplies the subject, the sender and the reply-to when the request does not
        give them. To send content that is not stored in a template, use Create Message. **The message:** The message
        has the template's HTML body, with the template's preview text added, and the template's text body. It has no
        AMP part. The message records the template: the message's ``template_id`` (Get Message) is the ID of this
        template. **Variables:** Values for the template's variables come only from each recipient's ``substitutions``.
        Every recipient must give a value for each required variable of the template (see ``variables`` on Get
        Template). If a recipient does not, the request is rejected with a 400 that names each recipient and the
        variables it does not give, and no message is sent. A value for a name that the template does not use is
        accepted. To fill a ``list`` variable, send an array; the template's ``variables`` show the fields each element
        needs. Your ``subject`` and ``headers`` resolve from the same values. A ``{{ name }}`` that has no value becomes
        empty. **Reserved variables:** The send supplies ``email`` for each recipient: the recipient's address. When the
        template's design uses ``unsubscribe_url``, the send also supplies it: a link made for each recipient. The
        message then carries ``List-Unsubscribe`` with that link and ``List-Unsubscribe-Post:
        List-Unsubscribe=One-Click``, so the unsubscribe button of a mail client works. That button suppresses the
        recipient for the sending domain at once. The link opens a confirmation page, and the suppression happens when
        the recipient confirms. A ``List-Unsubscribe`` or ``List-Unsubscribe-Post`` in your ``headers`` is dropped, in
        any letter case. When the design does not use ``unsubscribe_url``, no link is made and your headers are sent as
        you give them. A recipient's own value for a reserved variable is replaced. **Fields that are not accepted:**
        These fields at the top of the request are rejected with a 400. Any value except ``null`` is rejected, ``""``
        and ``{}`` included. - ``substitutions``: ``substitutions go on each recipient, not at the top of the request``
        - ``text_content``, ``html_content`` and ``amp_content``: `` is not accepted, the template supplies the body``,
            with the name of the field

        A request with more than one of them gets the error for the first in this list. These fields are checked as soon
        as the request body is read, before the rest of the request. **Sender:**
        - When the request has no ``from``, the message is sent from the template's default sender. When the template
            has no default sender, the request is rejected with a 400 ``from is required because the template has no
            default sender``. - A ``from`` given in the request is used even when the template has a default sender. It
            must have an ``email``, and it is checked as on Create Message. - The sender, the request's or the
            template's, must be from a domain you own with valid DNS records. - When the request has no ``reply_to`` and
            no ``reply-to`` in ``headers``, the template's reply-to is used. **Subject:**
        The request's ``subject`` is used when it holds more than spaces. If not, the template's published subject is
        used. When neither has a subject, the request is rejected with a 400 ``the template has no subject, publish one
        on the template page or pass subject``. **Headers and subject:**
        - Header names must be visible ASCII with no space and no colon. An empty name, or one holding a space, a colon
            or a line break, is rejected. - A substitution value that a header uses must not contain a line break. Such
            a request is rejected, and the error names the recipient. - A ``{{ name }}`` in a subject that carries an
            emoji or an accented character is replaced before the message is built, on every send.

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
            url_template=self._server.default("/v2/accounts/{account_id}/messages/template"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateTemplateMessageRequest | CreateTemplateMessageRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[CreateMessageResponse],
            error_mapper=create_template_message_error_mapper,
            request_options=request_options,
        )

    def get_message(
        self, account_id: UUID, message_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Message, GetMessageErrorBody]:
        """Returns the complete message by its ID, including raw content and parsed content structure. Access requires
        ``messages:read:all`` or a read role matching the message's sender domain.

        Args:
            account_id: Account ID
            message_id: Message API ID. Accepts the generated Message-ID returned by `Create Message
                <https://ahasend.com/docs/api-reference/messages/create-message>`__ or `Create Template Message
                <https://ahasend.com/docs/api-reference/messages/create-template-message>`__, for example
                ``<uuid@example.com>``, or the bare UUID portion.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/messages/{message_id}"),
            path_params=[param[UUID]("account_id", account_id), param[str]("message_id", message_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[Message],
            error_mapper=get_message_error_mapper,
            request_options=request_options,
        )

    def get_messages(
        self,
        account_id: UUID,
        *,
        status: str | None = None,
        sender: EmailStr | None = None,
        recipient: EmailStr | None = None,
        subject: str | None = None,
        message_id_header: str | None = None,
        tags: str | None = None,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedMessagesResponse, GetMessagesErrorBody]:
        """Returns a list of message summaries for the account. Can be filtered by various parameters.

        ``messages:read:all`` can read across the account. Domain-scoped keys see only messages for domains authorized
        by their matching read roles.

        Args:
            account_id: Account ID
            status: Filter by comma-separated list of message statuses. Allowed values are: ``Received``, ``Delivered``,
                ``Opened``, ``Clicked``, ``Deferred``, ``Bounced``, ``Failed``, ``Suppressed``, ``Sandbox Delivered``,
                ``Sandbox Deferred``, ``Sandbox Failed``, ``Sandbox Bounced``, and ``Sandbox Suppressed``. Delivery and
                engagement statuses are cumulative: ``Delivered`` also matches messages currently marked ``Opened`` or
                ``Clicked``, and ``Opened`` also matches messages currently marked ``Clicked``.
            sender: Sender email address (must be from domain in API key scopes)
            recipient: Recipient email address
            subject: Filter by subject text
            message_id_header: Filter by message ID header (same ID returned by CreateMessage API)
            tags: Filter by comma-separated list of tags (max 20)
            from_time: Filter messages created after this time (RFC3339 format)
            to_time: Filter messages created before this time (RFC3339 format)
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/messages"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[str | None]("status", status),
                param[EmailStr | None]("sender", sender),
                param[EmailStr | None]("recipient", recipient),
                param[str | None]("subject", subject),
                param[str | None]("message_id_header", message_id_header),
                param[str | None]("tags", tags),
                param[RFC3339DateTime | None]("from_time", from_time),
                param[RFC3339DateTime | None]("to_time", to_time),
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[PaginatedMessagesResponse],
            error_mapper=get_messages_error_mapper,
            request_options=request_options,
        )


class AsyncMessagesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_message(
        self, account_id: UUID, message_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, CancelMessageErrorBody]:
        """Cancels a scheduled message. Access requires ``messages:cancel:all`` or a cancel role matching the message's
        sender domain.

        Args:
            account_id: Account ID
            message_id: Message API ID. Accepts the generated Message-ID returned by `Create Message
                <https://ahasend.com/docs/api-reference/messages/create-message>`__ or `Create Template Message
                <https://ahasend.com/docs/api-reference/messages/create-template-message>`__, for example
                ``<uuid@example.com>``, or the bare UUID portion.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/messages/{message_id}/cancel"),
            path_params=[param[UUID]("account_id", account_id), param[str]("message_id", message_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[SuccessResponse],
            error_mapper=cancel_message_error_mapper,
            request_options=request_options,
        )

    async def create_conversation_message(
        self,
        account_id: UUID,
        body: CreateConversationMessageRequest | CreateConversationMessageRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMessageResponse, CreateConversationMessageErrorBody]:
        """Creates and sends a conversational message (with support for CC and BCC) to one or more recipients. This API
        does not support template substitutions, use Create Message instead if you need substitutions.

        **Validation Requirements:**
        - Either ``text_content`` or ``html_content`` is required
        - ``from.email`` must be from a domain you own with valid DNS records
        - ``retention.metadata`` must be between 1 and 30 days
        - ``retention.data`` must be between 0 and 30 days
        - If the ``reply_to`` parameter is provided, do not include ``reply-to`` in headers
        - If the ``cc`` parameter is provided, do not include ``cc`` in headers
        - ``message-id`` header will be ignored and automatically generated
        - header names must be visible ASCII with no space and no colon; an empty name, or one holding a space, a colon
            or a line break, is rejected
        - Schedule times must be in RFC3339 format
        - ``schedule.first_attempt`` must be in the future and within 7 days of the request
        - ``schedule.expires`` must be in the future and within 8 days of the request

        Authorization uses the domain in ``from.email``: either ``messages:send:all`` or the matching domain-specific
        send role is sufficient.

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
            url_template=self._server.default("/v2/accounts/{account_id}/messages/conversation"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateConversationMessageRequest | CreateConversationMessageRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[CreateMessageResponse],
            error_mapper=create_conversation_message_error_mapper,
            request_options=request_options,
        )

    async def create_message(
        self,
        account_id: UUID,
        body: CreateMessageRequest | CreateMessageRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMessageResponse, CreateMessageErrorBody]:
        """Creates and sends a message to one or more recipients. This API cannot be used if you want to send a
        conversational/P2P message and set CC or BCC. Use Create Conversation Message instead.

        **Validation Requirements:**
        - Either ``text_content`` or ``html_content`` is required
        - ``from.email`` must be from a domain you own with valid DNS records
        - ``retention.metadata`` must be between 1 and 30 days
        - ``retention.data`` must be between 0 and 30 days
        - If ``reply_to`` is provided, do not include ``reply-to`` in headers
        - ``message-id`` header will be ignored and automatically generated
        - Schedule times must be in RFC3339 format
        - ``schedule.first_attempt`` must be in the future and within 7 days of the request
        - ``schedule.expires`` must be in the future and within 8 days of the request

        **Headers and subject:**
        - Header names must be visible ASCII with no space and no colon. An empty name, or one holding a space, a colon
            or a line break, is rejected.
        - A substitution value that a header uses must not contain a line break. Such a request is rejected, and the
            error names the recipient.
        - A ``{{ name }}`` in a subject that carries an emoji or an accented character is replaced before the message is
            built, for each recipient whose message carries substitutions. Such a subject is rejected when it holds
            template syntax other than ``{{ name }}``, when a substitution value holds ``{{``, ``{%`` or ``{#``, or when
            the subject and the values combine into template syntax. See ``subject``.

        Authorization uses the domain in ``from.email``: either ``messages:send:all`` or the matching domain-specific
        send role is sufficient.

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
            url_template=self._server.default("/v2/accounts/{account_id}/messages"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateMessageRequest | CreateMessageRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[CreateMessageResponse],
            error_mapper=create_message_error_mapper,
            request_options=request_options,
        )

    async def create_template_message(
        self,
        account_id: UUID,
        body: CreateTemplateMessageRequest | CreateTemplateMessageRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMessageResponse, CreateTemplateMessageErrorBody]:
        """Sends a stored transactional template to one or more recipients. Each recipient gets a separate message. The
        template supplies the body. It also supplies the subject, the sender and the reply-to when the request does not
        give them. To send content that is not stored in a template, use Create Message. **The message:** The message
        has the template's HTML body, with the template's preview text added, and the template's text body. It has no
        AMP part. The message records the template: the message's ``template_id`` (Get Message) is the ID of this
        template. **Variables:** Values for the template's variables come only from each recipient's ``substitutions``.
        Every recipient must give a value for each required variable of the template (see ``variables`` on Get
        Template). If a recipient does not, the request is rejected with a 400 that names each recipient and the
        variables it does not give, and no message is sent. A value for a name that the template does not use is
        accepted. To fill a ``list`` variable, send an array; the template's ``variables`` show the fields each element
        needs. Your ``subject`` and ``headers`` resolve from the same values. A ``{{ name }}`` that has no value becomes
        empty. **Reserved variables:** The send supplies ``email`` for each recipient: the recipient's address. When the
        template's design uses ``unsubscribe_url``, the send also supplies it: a link made for each recipient. The
        message then carries ``List-Unsubscribe`` with that link and ``List-Unsubscribe-Post:
        List-Unsubscribe=One-Click``, so the unsubscribe button of a mail client works. That button suppresses the
        recipient for the sending domain at once. The link opens a confirmation page, and the suppression happens when
        the recipient confirms. A ``List-Unsubscribe`` or ``List-Unsubscribe-Post`` in your ``headers`` is dropped, in
        any letter case. When the design does not use ``unsubscribe_url``, no link is made and your headers are sent as
        you give them. A recipient's own value for a reserved variable is replaced. **Fields that are not accepted:**
        These fields at the top of the request are rejected with a 400. Any value except ``null`` is rejected, ``""``
        and ``{}`` included. - ``substitutions``: ``substitutions go on each recipient, not at the top of the request``
        - ``text_content``, ``html_content`` and ``amp_content``: `` is not accepted, the template supplies the body``,
            with the name of the field

        A request with more than one of them gets the error for the first in this list. These fields are checked as soon
        as the request body is read, before the rest of the request. **Sender:**
        - When the request has no ``from``, the message is sent from the template's default sender. When the template
            has no default sender, the request is rejected with a 400 ``from is required because the template has no
            default sender``. - A ``from`` given in the request is used even when the template has a default sender. It
            must have an ``email``, and it is checked as on Create Message. - The sender, the request's or the
            template's, must be from a domain you own with valid DNS records. - When the request has no ``reply_to`` and
            no ``reply-to`` in ``headers``, the template's reply-to is used. **Subject:**
        The request's ``subject`` is used when it holds more than spaces. If not, the template's published subject is
        used. When neither has a subject, the request is rejected with a 400 ``the template has no subject, publish one
        on the template page or pass subject``. **Headers and subject:**
        - Header names must be visible ASCII with no space and no colon. An empty name, or one holding a space, a colon
            or a line break, is rejected. - A substitution value that a header uses must not contain a line break. Such
            a request is rejected, and the error names the recipient. - A ``{{ name }}`` in a subject that carries an
            emoji or an accented character is replaced before the message is built, on every send.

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
            url_template=self._server.default("/v2/accounts/{account_id}/messages/template"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateTemplateMessageRequest | CreateTemplateMessageRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[CreateMessageResponse],
            error_mapper=create_template_message_error_mapper,
            request_options=request_options,
        )

    async def get_message(
        self, account_id: UUID, message_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Message, GetMessageErrorBody]:
        """Returns the complete message by its ID, including raw content and parsed content structure. Access requires
        ``messages:read:all`` or a read role matching the message's sender domain.

        Args:
            account_id: Account ID
            message_id: Message API ID. Accepts the generated Message-ID returned by `Create Message
                <https://ahasend.com/docs/api-reference/messages/create-message>`__ or `Create Template Message
                <https://ahasend.com/docs/api-reference/messages/create-template-message>`__, for example
                ``<uuid@example.com>``, or the bare UUID portion.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/messages/{message_id}"),
            path_params=[param[UUID]("account_id", account_id), param[str]("message_id", message_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[Message],
            error_mapper=get_message_error_mapper,
            request_options=request_options,
        )

    async def get_messages(
        self,
        account_id: UUID,
        *,
        status: str | None = None,
        sender: EmailStr | None = None,
        recipient: EmailStr | None = None,
        subject: str | None = None,
        message_id_header: str | None = None,
        tags: str | None = None,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedMessagesResponse, GetMessagesErrorBody]:
        """Returns a list of message summaries for the account. Can be filtered by various parameters.

        ``messages:read:all`` can read across the account. Domain-scoped keys see only messages for domains authorized
        by their matching read roles.

        Args:
            account_id: Account ID
            status: Filter by comma-separated list of message statuses. Allowed values are: ``Received``, ``Delivered``,
                ``Opened``, ``Clicked``, ``Deferred``, ``Bounced``, ``Failed``, ``Suppressed``, ``Sandbox Delivered``,
                ``Sandbox Deferred``, ``Sandbox Failed``, ``Sandbox Bounced``, and ``Sandbox Suppressed``. Delivery and
                engagement statuses are cumulative: ``Delivered`` also matches messages currently marked ``Opened`` or
                ``Clicked``, and ``Opened`` also matches messages currently marked ``Clicked``.
            sender: Sender email address (must be from domain in API key scopes)
            recipient: Recipient email address
            subject: Filter by subject text
            message_id_header: Filter by message ID header (same ID returned by CreateMessage API)
            tags: Filter by comma-separated list of tags (max 20)
            from_time: Filter messages created after this time (RFC3339 format)
            to_time: Filter messages created before this time (RFC3339 format)
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/messages"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[str | None]("status", status),
                param[EmailStr | None]("sender", sender),
                param[EmailStr | None]("recipient", recipient),
                param[str | None]("subject", subject),
                param[str | None]("message_id_header", message_id_header),
                param[str | None]("tags", tags),
                param[RFC3339DateTime | None]("from_time", from_time),
                param[RFC3339DateTime | None]("to_time", to_time),
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[PaginatedMessagesResponse],
            error_mapper=get_messages_error_mapper,
            request_options=request_options,
        )
