from __future__ import annotations

from uuid import UUID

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
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_bounce_statistics_error import GetBounceStatisticsErrorBody, get_bounce_statistics_error_mapper
from ..errors.get_deliverability_statistics_error import (
    GetDeliverabilityStatisticsErrorBody,
    get_deliverability_statistics_error_mapper,
)
from ..errors.get_delivery_time_statistics_error import (
    GetDeliveryTimeStatisticsErrorBody,
    get_delivery_time_statistics_error_mapper,
)
from ..models.bounce_statistics_response import BounceStatisticsResponse
from ..models.deliverability_statistics_response import DeliverabilityStatisticsResponse
from ..models.delivery_time_statistics_response import DeliveryTimeStatisticsResponse
from ..models.enums.group_by import GroupBy, GroupByOrStr
from ..server.server import Server


class Statistics:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StatisticsWithRawResponse(client, server, auth)

    def get_bounce_statistics(
        self,
        account_id: UUID,
        *,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        sender_domain: str | None = None,
        recipient_domains: str | None = None,
        tags: str | None = None,
        group_by: GroupByOrStr | None = GroupBy.DAY,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BounceStatisticsResponse:
        """Returns transactional bounce statistics grouped by classification

        The global statistics role can query all sender domains. A domain-scoped key is limited to authorized domains
        and must authorize every comma-separated value supplied in ``sender_domain``.

        **Query Parameters:**
        - ``from_time``: Filter statistics after this date (RFC3339 format)
        - ``to_time``: Filter statistics before this date (RFC3339 format)
        - ``sender_domain``: Filter by sender domain
        - ``recipient_domains``: Filter by recipient domain
        - ``tags``: Filter by tags (comma-separated)
        - ``group_by``: Group by time period (hour, day, week, month)

        Args:
            account_id: Account ID
            from_time: Filter statistics after this datetime (RFC3339 format)
            to_time: Filter statistics before this datetime (RFC3339 format)
            sender_domain: Comma-separated sender domains; the key must authorize every requested domain
            recipient_domains: Filter by a comma separated list of recipient domains
            tags: Filter by tags (comma-separated)
            group_by: Group by time period
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Bounce statistics

        Raises:
            ApiError: Bad request Unauthorized Forbidden Too many requests (rate limited to 1 request per second)
                Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_bounce_statistics(
                account_id,
                from_time=from_time,
                to_time=to_time,
                sender_domain=sender_domain,
                recipient_domains=recipient_domains,
                tags=tags,
                group_by=group_by,
                request_options=request_options,
            ),
        )

    def get_deliverability_statistics(
        self,
        account_id: UUID,
        *,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        sender_domain: str | None = None,
        recipient_domains: str | None = None,
        tags: str | None = None,
        group_by: GroupByOrStr | None = GroupBy.DAY,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeliverabilityStatisticsResponse:
        """Returns transactional deliverability statistics grouped by status

        The global statistics role can query all sender domains. A domain-scoped key is limited to authorized domains
        and must authorize every comma-separated value supplied in ``sender_domain``.

        **Query Parameters:**
        - ``from_time``: Filter statistics after this date (RFC3339 format)
        - ``to_time``: Filter statistics before this date (RFC3339 format)
        - ``sender_domain``: Filter by sender domain
        - ``recipient_domains``: Filter by recipient domain
        - ``tags``: Filter by tags (comma-separated)
        - ``group_by``: Group by time period (hour, day, week, month)

        Args:
            account_id: Account ID
            from_time: Filter statistics after this datetime (RFC3339 format)
            to_time: Filter statistics before this datetime (RFC3339 format)
            sender_domain: Comma-separated sender domains; the key must authorize every requested domain
            recipient_domains: Filter by a comma separated list of recipient domains
            tags: Filter by tags (comma-separated)
            group_by: Group by time period
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deliverability statistics

        Raises:
            ApiError: Bad request Unauthorized Forbidden Too many requests (rate limited to 1 request per second)
                Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_deliverability_statistics(
                account_id,
                from_time=from_time,
                to_time=to_time,
                sender_domain=sender_domain,
                recipient_domains=recipient_domains,
                tags=tags,
                group_by=group_by,
                request_options=request_options,
            ),
        )

    def get_delivery_time_statistics(
        self,
        account_id: UUID,
        *,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        sender_domain: str | None = None,
        recipient_domains: str | None = None,
        tags: str | None = None,
        group_by: GroupByOrStr | None = GroupBy.DAY,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeliveryTimeStatisticsResponse:
        """Returns transactional delivery time statistics grouped by recipient domain

        The global statistics role can query all sender domains. A domain-scoped key is limited to authorized domains
        and must authorize every comma-separated value supplied in ``sender_domain``.

        **Query Parameters:**
        - ``from_time``: Filter statistics after this date (RFC3339 format)
        - ``to_time``: Filter statistics before this date (RFC3339 format)
        - ``sender_domain``: Filter by sender domain
        - ``recipient_domains``: Filter by recipient domains
        - ``tags``: Filter by tags (comma-separated)
        - ``group_by``: Group by time period (hour, day, week, month)

        Args:
            account_id: Account ID
            from_time: Filter statistics after this datetime (RFC3339 format)
            to_time: Filter statistics before this datetime (RFC3339 format)
            sender_domain: Comma-separated sender domains; the key must authorize every requested domain
            recipient_domains: Filter by a comma separated list of recipient domains
            tags: Filter by tags (comma-separated)
            group_by: Group by time period
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Delivery time statistics

        Raises:
            ApiError: Bad request Unauthorized Forbidden Too many requests (rate limited to 1 request per second)
                Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_delivery_time_statistics(
                account_id,
                from_time=from_time,
                to_time=to_time,
                sender_domain=sender_domain,
                recipient_domains=recipient_domains,
                tags=tags,
                group_by=group_by,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> StatisticsWithRawResponse:
        return self._with_raw_response


class AsyncStatistics:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStatisticsWithRawResponse(client, server, auth)

    async def get_bounce_statistics(
        self,
        account_id: UUID,
        *,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        sender_domain: str | None = None,
        recipient_domains: str | None = None,
        tags: str | None = None,
        group_by: GroupByOrStr | None = GroupBy.DAY,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BounceStatisticsResponse:
        """Returns transactional bounce statistics grouped by classification

        The global statistics role can query all sender domains. A domain-scoped key is limited to authorized domains
        and must authorize every comma-separated value supplied in ``sender_domain``.

        **Query Parameters:**
        - ``from_time``: Filter statistics after this date (RFC3339 format)
        - ``to_time``: Filter statistics before this date (RFC3339 format)
        - ``sender_domain``: Filter by sender domain
        - ``recipient_domains``: Filter by recipient domain
        - ``tags``: Filter by tags (comma-separated)
        - ``group_by``: Group by time period (hour, day, week, month)

        Args:
            account_id: Account ID
            from_time: Filter statistics after this datetime (RFC3339 format)
            to_time: Filter statistics before this datetime (RFC3339 format)
            sender_domain: Comma-separated sender domains; the key must authorize every requested domain
            recipient_domains: Filter by a comma separated list of recipient domains
            tags: Filter by tags (comma-separated)
            group_by: Group by time period
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Bounce statistics

        Raises:
            ApiError: Bad request Unauthorized Forbidden Too many requests (rate limited to 1 request per second)
                Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_bounce_statistics(
                account_id,
                from_time=from_time,
                to_time=to_time,
                sender_domain=sender_domain,
                recipient_domains=recipient_domains,
                tags=tags,
                group_by=group_by,
                request_options=request_options,
            ),
        )

    async def get_deliverability_statistics(
        self,
        account_id: UUID,
        *,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        sender_domain: str | None = None,
        recipient_domains: str | None = None,
        tags: str | None = None,
        group_by: GroupByOrStr | None = GroupBy.DAY,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeliverabilityStatisticsResponse:
        """Returns transactional deliverability statistics grouped by status

        The global statistics role can query all sender domains. A domain-scoped key is limited to authorized domains
        and must authorize every comma-separated value supplied in ``sender_domain``.

        **Query Parameters:**
        - ``from_time``: Filter statistics after this date (RFC3339 format)
        - ``to_time``: Filter statistics before this date (RFC3339 format)
        - ``sender_domain``: Filter by sender domain
        - ``recipient_domains``: Filter by recipient domain
        - ``tags``: Filter by tags (comma-separated)
        - ``group_by``: Group by time period (hour, day, week, month)

        Args:
            account_id: Account ID
            from_time: Filter statistics after this datetime (RFC3339 format)
            to_time: Filter statistics before this datetime (RFC3339 format)
            sender_domain: Comma-separated sender domains; the key must authorize every requested domain
            recipient_domains: Filter by a comma separated list of recipient domains
            tags: Filter by tags (comma-separated)
            group_by: Group by time period
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deliverability statistics

        Raises:
            ApiError: Bad request Unauthorized Forbidden Too many requests (rate limited to 1 request per second)
                Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_deliverability_statistics(
                account_id,
                from_time=from_time,
                to_time=to_time,
                sender_domain=sender_domain,
                recipient_domains=recipient_domains,
                tags=tags,
                group_by=group_by,
                request_options=request_options,
            ),
        )

    async def get_delivery_time_statistics(
        self,
        account_id: UUID,
        *,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        sender_domain: str | None = None,
        recipient_domains: str | None = None,
        tags: str | None = None,
        group_by: GroupByOrStr | None = GroupBy.DAY,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeliveryTimeStatisticsResponse:
        """Returns transactional delivery time statistics grouped by recipient domain

        The global statistics role can query all sender domains. A domain-scoped key is limited to authorized domains
        and must authorize every comma-separated value supplied in ``sender_domain``.

        **Query Parameters:**
        - ``from_time``: Filter statistics after this date (RFC3339 format)
        - ``to_time``: Filter statistics before this date (RFC3339 format)
        - ``sender_domain``: Filter by sender domain
        - ``recipient_domains``: Filter by recipient domains
        - ``tags``: Filter by tags (comma-separated)
        - ``group_by``: Group by time period (hour, day, week, month)

        Args:
            account_id: Account ID
            from_time: Filter statistics after this datetime (RFC3339 format)
            to_time: Filter statistics before this datetime (RFC3339 format)
            sender_domain: Comma-separated sender domains; the key must authorize every requested domain
            recipient_domains: Filter by a comma separated list of recipient domains
            tags: Filter by tags (comma-separated)
            group_by: Group by time period
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Delivery time statistics

        Raises:
            ApiError: Bad request Unauthorized Forbidden Too many requests (rate limited to 1 request per second)
                Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_delivery_time_statistics(
                account_id,
                from_time=from_time,
                to_time=to_time,
                sender_domain=sender_domain,
                recipient_domains=recipient_domains,
                tags=tags,
                group_by=group_by,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncStatisticsWithRawResponse:
        return self._with_raw_response


class StatisticsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_bounce_statistics(
        self,
        account_id: UUID,
        *,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        sender_domain: str | None = None,
        recipient_domains: str | None = None,
        tags: str | None = None,
        group_by: GroupByOrStr | None = GroupBy.DAY,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BounceStatisticsResponse, GetBounceStatisticsErrorBody]:
        """Returns transactional bounce statistics grouped by classification

        The global statistics role can query all sender domains. A domain-scoped key is limited to authorized domains
        and must authorize every comma-separated value supplied in ``sender_domain``.

        **Query Parameters:**
        - ``from_time``: Filter statistics after this date (RFC3339 format)
        - ``to_time``: Filter statistics before this date (RFC3339 format)
        - ``sender_domain``: Filter by sender domain
        - ``recipient_domains``: Filter by recipient domain
        - ``tags``: Filter by tags (comma-separated)
        - ``group_by``: Group by time period (hour, day, week, month)

        Args:
            account_id: Account ID
            from_time: Filter statistics after this datetime (RFC3339 format)
            to_time: Filter statistics before this datetime (RFC3339 format)
            sender_domain: Comma-separated sender domains; the key must authorize every requested domain
            recipient_domains: Filter by a comma separated list of recipient domains
            tags: Filter by tags (comma-separated)
            group_by: Group by time period
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/statistics/transactional/bounce"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[RFC3339DateTime | None]("from_time", from_time),
                param[RFC3339DateTime | None]("to_time", to_time),
                param[str | None]("sender_domain", sender_domain),
                param[str | None]("recipient_domains", recipient_domains),
                param[str | None]("tags", tags),
                param[GroupByOrStr | None]("group_by", group_by),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[BounceStatisticsResponse],
            error_mapper=get_bounce_statistics_error_mapper,
            request_options=request_options,
        )

    def get_deliverability_statistics(
        self,
        account_id: UUID,
        *,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        sender_domain: str | None = None,
        recipient_domains: str | None = None,
        tags: str | None = None,
        group_by: GroupByOrStr | None = GroupBy.DAY,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeliverabilityStatisticsResponse, GetDeliverabilityStatisticsErrorBody]:
        """Returns transactional deliverability statistics grouped by status

        The global statistics role can query all sender domains. A domain-scoped key is limited to authorized domains
        and must authorize every comma-separated value supplied in ``sender_domain``.

        **Query Parameters:**
        - ``from_time``: Filter statistics after this date (RFC3339 format)
        - ``to_time``: Filter statistics before this date (RFC3339 format)
        - ``sender_domain``: Filter by sender domain
        - ``recipient_domains``: Filter by recipient domain
        - ``tags``: Filter by tags (comma-separated)
        - ``group_by``: Group by time period (hour, day, week, month)

        Args:
            account_id: Account ID
            from_time: Filter statistics after this datetime (RFC3339 format)
            to_time: Filter statistics before this datetime (RFC3339 format)
            sender_domain: Comma-separated sender domains; the key must authorize every requested domain
            recipient_domains: Filter by a comma separated list of recipient domains
            tags: Filter by tags (comma-separated)
            group_by: Group by time period
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/statistics/transactional/deliverability"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[RFC3339DateTime | None]("from_time", from_time),
                param[RFC3339DateTime | None]("to_time", to_time),
                param[str | None]("sender_domain", sender_domain),
                param[str | None]("recipient_domains", recipient_domains),
                param[str | None]("tags", tags),
                param[GroupByOrStr | None]("group_by", group_by),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[DeliverabilityStatisticsResponse],
            error_mapper=get_deliverability_statistics_error_mapper,
            request_options=request_options,
        )

    def get_delivery_time_statistics(
        self,
        account_id: UUID,
        *,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        sender_domain: str | None = None,
        recipient_domains: str | None = None,
        tags: str | None = None,
        group_by: GroupByOrStr | None = GroupBy.DAY,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeliveryTimeStatisticsResponse, GetDeliveryTimeStatisticsErrorBody]:
        """Returns transactional delivery time statistics grouped by recipient domain

        The global statistics role can query all sender domains. A domain-scoped key is limited to authorized domains
        and must authorize every comma-separated value supplied in ``sender_domain``.

        **Query Parameters:**
        - ``from_time``: Filter statistics after this date (RFC3339 format)
        - ``to_time``: Filter statistics before this date (RFC3339 format)
        - ``sender_domain``: Filter by sender domain
        - ``recipient_domains``: Filter by recipient domains
        - ``tags``: Filter by tags (comma-separated)
        - ``group_by``: Group by time period (hour, day, week, month)

        Args:
            account_id: Account ID
            from_time: Filter statistics after this datetime (RFC3339 format)
            to_time: Filter statistics before this datetime (RFC3339 format)
            sender_domain: Comma-separated sender domains; the key must authorize every requested domain
            recipient_domains: Filter by a comma separated list of recipient domains
            tags: Filter by tags (comma-separated)
            group_by: Group by time period
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/statistics/transactional/delivery-time"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[RFC3339DateTime | None]("from_time", from_time),
                param[RFC3339DateTime | None]("to_time", to_time),
                param[str | None]("sender_domain", sender_domain),
                param[str | None]("recipient_domains", recipient_domains),
                param[str | None]("tags", tags),
                param[GroupByOrStr | None]("group_by", group_by),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[DeliveryTimeStatisticsResponse],
            error_mapper=get_delivery_time_statistics_error_mapper,
            request_options=request_options,
        )


class AsyncStatisticsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_bounce_statistics(
        self,
        account_id: UUID,
        *,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        sender_domain: str | None = None,
        recipient_domains: str | None = None,
        tags: str | None = None,
        group_by: GroupByOrStr | None = GroupBy.DAY,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BounceStatisticsResponse, GetBounceStatisticsErrorBody]:
        """Returns transactional bounce statistics grouped by classification

        The global statistics role can query all sender domains. A domain-scoped key is limited to authorized domains
        and must authorize every comma-separated value supplied in ``sender_domain``.

        **Query Parameters:**
        - ``from_time``: Filter statistics after this date (RFC3339 format)
        - ``to_time``: Filter statistics before this date (RFC3339 format)
        - ``sender_domain``: Filter by sender domain
        - ``recipient_domains``: Filter by recipient domain
        - ``tags``: Filter by tags (comma-separated)
        - ``group_by``: Group by time period (hour, day, week, month)

        Args:
            account_id: Account ID
            from_time: Filter statistics after this datetime (RFC3339 format)
            to_time: Filter statistics before this datetime (RFC3339 format)
            sender_domain: Comma-separated sender domains; the key must authorize every requested domain
            recipient_domains: Filter by a comma separated list of recipient domains
            tags: Filter by tags (comma-separated)
            group_by: Group by time period
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/statistics/transactional/bounce"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[RFC3339DateTime | None]("from_time", from_time),
                param[RFC3339DateTime | None]("to_time", to_time),
                param[str | None]("sender_domain", sender_domain),
                param[str | None]("recipient_domains", recipient_domains),
                param[str | None]("tags", tags),
                param[GroupByOrStr | None]("group_by", group_by),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[BounceStatisticsResponse],
            error_mapper=get_bounce_statistics_error_mapper,
            request_options=request_options,
        )

    async def get_deliverability_statistics(
        self,
        account_id: UUID,
        *,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        sender_domain: str | None = None,
        recipient_domains: str | None = None,
        tags: str | None = None,
        group_by: GroupByOrStr | None = GroupBy.DAY,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeliverabilityStatisticsResponse, GetDeliverabilityStatisticsErrorBody]:
        """Returns transactional deliverability statistics grouped by status

        The global statistics role can query all sender domains. A domain-scoped key is limited to authorized domains
        and must authorize every comma-separated value supplied in ``sender_domain``.

        **Query Parameters:**
        - ``from_time``: Filter statistics after this date (RFC3339 format)
        - ``to_time``: Filter statistics before this date (RFC3339 format)
        - ``sender_domain``: Filter by sender domain
        - ``recipient_domains``: Filter by recipient domain
        - ``tags``: Filter by tags (comma-separated)
        - ``group_by``: Group by time period (hour, day, week, month)

        Args:
            account_id: Account ID
            from_time: Filter statistics after this datetime (RFC3339 format)
            to_time: Filter statistics before this datetime (RFC3339 format)
            sender_domain: Comma-separated sender domains; the key must authorize every requested domain
            recipient_domains: Filter by a comma separated list of recipient domains
            tags: Filter by tags (comma-separated)
            group_by: Group by time period
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/statistics/transactional/deliverability"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[RFC3339DateTime | None]("from_time", from_time),
                param[RFC3339DateTime | None]("to_time", to_time),
                param[str | None]("sender_domain", sender_domain),
                param[str | None]("recipient_domains", recipient_domains),
                param[str | None]("tags", tags),
                param[GroupByOrStr | None]("group_by", group_by),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[DeliverabilityStatisticsResponse],
            error_mapper=get_deliverability_statistics_error_mapper,
            request_options=request_options,
        )

    async def get_delivery_time_statistics(
        self,
        account_id: UUID,
        *,
        from_time: RFC3339DateTime | None = None,
        to_time: RFC3339DateTime | None = None,
        sender_domain: str | None = None,
        recipient_domains: str | None = None,
        tags: str | None = None,
        group_by: GroupByOrStr | None = GroupBy.DAY,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeliveryTimeStatisticsResponse, GetDeliveryTimeStatisticsErrorBody]:
        """Returns transactional delivery time statistics grouped by recipient domain

        The global statistics role can query all sender domains. A domain-scoped key is limited to authorized domains
        and must authorize every comma-separated value supplied in ``sender_domain``.

        **Query Parameters:**
        - ``from_time``: Filter statistics after this date (RFC3339 format)
        - ``to_time``: Filter statistics before this date (RFC3339 format)
        - ``sender_domain``: Filter by sender domain
        - ``recipient_domains``: Filter by recipient domains
        - ``tags``: Filter by tags (comma-separated)
        - ``group_by``: Group by time period (hour, day, week, month)

        Args:
            account_id: Account ID
            from_time: Filter statistics after this datetime (RFC3339 format)
            to_time: Filter statistics before this datetime (RFC3339 format)
            sender_domain: Comma-separated sender domains; the key must authorize every requested domain
            recipient_domains: Filter by a comma separated list of recipient domains
            tags: Filter by tags (comma-separated)
            group_by: Group by time period
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/statistics/transactional/delivery-time"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[RFC3339DateTime | None]("from_time", from_time),
                param[RFC3339DateTime | None]("to_time", to_time),
                param[str | None]("sender_domain", sender_domain),
                param[str | None]("recipient_domains", recipient_domains),
                param[str | None]("tags", tags),
                param[GroupByOrStr | None]("group_by", group_by),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[DeliveryTimeStatisticsResponse],
            error_mapper=get_delivery_time_statistics_error_mapper,
            request_options=request_options,
        )
