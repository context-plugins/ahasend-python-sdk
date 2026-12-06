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
from ..errors.check_domain_dns_error import CheckDomainDnsErrorBody, check_domain_dns_error_mapper
from ..errors.create_domain_error import CreateDomainErrorBody, create_domain_error_mapper
from ..errors.delete_domain_error import DeleteDomainErrorBody, delete_domain_error_mapper
from ..errors.get_domain_error import GetDomainErrorBody, get_domain_error_mapper
from ..errors.get_domains_error import GetDomainsErrorBody, get_domains_error_mapper
from ..errors.update_domain_error import UpdateDomainErrorBody, update_domain_error_mapper
from ..models.create_domain_request import CreateDomainRequest, CreateDomainRequestDict
from ..models.domain import Domain
from ..models.enums.sending_type_get_domains import SendingTypeGetDomainsOrStr
from ..models.paginated_domains_response import PaginatedDomainsResponse
from ..models.success_response import SuccessResponse
from ..models.update_domain_request import UpdateDomainRequest, UpdateDomainRequestDict
from ..server.server import Server


class Domains:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DomainsWithRawResponse(client, server, auth)

    def check_domain_dns(
        self, account_id: UUID, domain: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Domain:
        """Triggers a DNS validation check for the domain. If the domain was checked within the last 60 seconds, the
        cached validation result is returned instead of performing a fresh lookup.

        Args:
            account_id: Account ID
            domain: Domain name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Domain DNS status

        Raises:
            ApiError: Unauthorized Forbidden Domain not found Internal server error Managed DNS is currently unavailable
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.check_domain_dns(account_id, domain, request_options=request_options))

    def create_domain(
        self,
        account_id: UUID,
        body: CreateDomainRequest | CreateDomainRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Domain:
        """Creates a new domain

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
            Domain created successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Either the domain already exists on the account or the
                idempotency-key execution is in progress. The in-progress case is identified only by
                ``Idempotent-Replayed: false`` plus a positive integer ``Retry-After``. A new duplicate-domain response
                has neither header; a stored replay of that response has ``Idempotent-Replayed: true``. The message is
                not a stable discriminator. Idempotency key was already used with a different HTTP method, resolved
                request path, or request body. This response includes neither ``Idempotent-Replayed`` nor
                ``Retry-After``. Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.create_domain(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def delete_domain(
        self, account_id: UUID, domain: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Deletes a domain

        Args:
            account_id: Account ID
            domain: Domain name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Domain deleted successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden. For example, the API key cannot delete the domain, or sending
                from the domain is paused. You cannot delete a domain while sending from it is paused. Domain not found
                Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.delete_domain(account_id, domain, request_options=request_options))

    def get_domain(
        self, account_id: UUID, domain: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Domain:
        """Returns a specific domain by name

        Args:
            account_id: Account ID
            domain: Domain name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Domain details

        Raises:
            ApiError: Bad request Unauthorized Forbidden Domain not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_domain(account_id, domain, request_options=request_options))

    def get_domains(
        self,
        account_id: UUID,
        *,
        dns_valid: bool | None = None,
        sending_type: SendingTypeGetDomainsOrStr | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PaginatedDomainsResponse:
        """Returns a list of domains for the account

        Args:
            account_id: Account ID
            dns_valid: Filter results by DNS validation status
            sending_type: Filter results by sending type
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of domains

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_domains(
                account_id,
                dns_valid=dns_valid,
                sending_type=sending_type,
                limit=limit,
                after=after,
                before=before,
                request_options=request_options,
            ),
        )

    def update_domain(
        self,
        account_id: UUID,
        domain: str,
        body: UpdateDomainRequest | UpdateDomainRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Domain:
        """Updates DNS domain settings such as custom subdomains and DKIM rotation interval.

        Args:
            account_id: Account ID
            domain: Domain name
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Domain updated successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Domain not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.update_domain(account_id, domain, body, request_options=request_options))

    @property
    def with_raw_response(self) -> DomainsWithRawResponse:
        return self._with_raw_response


class AsyncDomains:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDomainsWithRawResponse(client, server, auth)

    async def check_domain_dns(
        self, account_id: UUID, domain: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Domain:
        """Triggers a DNS validation check for the domain. If the domain was checked within the last 60 seconds, the
        cached validation result is returned instead of performing a fresh lookup.

        Args:
            account_id: Account ID
            domain: Domain name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Domain DNS status

        Raises:
            ApiError: Unauthorized Forbidden Domain not found Internal server error Managed DNS is currently unavailable
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.check_domain_dns(account_id, domain, request_options=request_options)
        )

    async def create_domain(
        self,
        account_id: UUID,
        body: CreateDomainRequest | CreateDomainRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Domain:
        """Creates a new domain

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
            Domain created successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Either the domain already exists on the account or the
                idempotency-key execution is in progress. The in-progress case is identified only by
                ``Idempotent-Replayed: false`` plus a positive integer ``Retry-After``. A new duplicate-domain response
                has neither header; a stored replay of that response has ``Idempotent-Replayed: true``. The message is
                not a stable discriminator. Idempotency key was already used with a different HTTP method, resolved
                request path, or request body. This response includes neither ``Idempotent-Replayed`` nor
                ``Retry-After``. Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.create_domain(
                account_id, body, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def delete_domain(
        self, account_id: UUID, domain: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SuccessResponse:
        """Deletes a domain

        Args:
            account_id: Account ID
            domain: Domain name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Domain deleted successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden. For example, the API key cannot delete the domain, or sending
                from the domain is paused. You cannot delete a domain while sending from it is paused. Domain not found
                Internal server error ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.delete_domain(account_id, domain, request_options=request_options))

    async def get_domain(
        self, account_id: UUID, domain: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Domain:
        """Returns a specific domain by name

        Args:
            account_id: Account ID
            domain: Domain name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Domain details

        Raises:
            ApiError: Bad request Unauthorized Forbidden Domain not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.get_domain(account_id, domain, request_options=request_options))

    async def get_domains(
        self,
        account_id: UUID,
        *,
        dns_valid: bool | None = None,
        sending_type: SendingTypeGetDomainsOrStr | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PaginatedDomainsResponse:
        """Returns a list of domains for the account

        Args:
            account_id: Account ID
            dns_valid: Filter results by DNS validation status
            sending_type: Filter results by sending type
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of domains

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal server error ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_domains(
                account_id,
                dns_valid=dns_valid,
                sending_type=sending_type,
                limit=limit,
                after=after,
                before=before,
                request_options=request_options,
            ),
        )

    async def update_domain(
        self,
        account_id: UUID,
        domain: str,
        body: UpdateDomainRequest | UpdateDomainRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Domain:
        """Updates DNS domain settings such as custom subdomains and DKIM rotation interval.

        Args:
            account_id: Account ID
            domain: Domain name
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Domain updated successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Domain not found Internal server error ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.update_domain(account_id, domain, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDomainsWithRawResponse:
        return self._with_raw_response


class DomainsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def check_domain_dns(
        self, account_id: UUID, domain: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Domain, CheckDomainDnsErrorBody]:
        """Triggers a DNS validation check for the domain. If the domain was checked within the last 60 seconds, the
        cached validation result is returned instead of performing a fresh lookup.

        Args:
            account_id: Account ID
            domain: Domain name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/accounts/{account_id}/domains/{domain}/check-dns"),
            path_params=[param[UUID]("account_id", account_id), param[str]("domain", domain)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Domain],
            error_mapper=check_domain_dns_error_mapper,
            request_options=request_options,
        )

    def create_domain(
        self,
        account_id: UUID,
        body: CreateDomainRequest | CreateDomainRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Domain, CreateDomainErrorBody]:
        """Creates a new domain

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
            url_template=self._server.default("/v2/accounts/{account_id}/domains"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateDomainRequest | CreateDomainRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Domain],
            error_mapper=create_domain_error_mapper,
            request_options=request_options,
        )

    def delete_domain(
        self, account_id: UUID, domain: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteDomainErrorBody]:
        """Deletes a domain

        Args:
            account_id: Account ID
            domain: Domain name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/domains/{domain}"),
            path_params=[param[UUID]("account_id", account_id), param[str]("domain", domain)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=json_decoder[SuccessResponse],
            error_mapper=delete_domain_error_mapper,
            request_options=request_options,
        )

    def get_domain(
        self, account_id: UUID, domain: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Domain, GetDomainErrorBody]:
        """Returns a specific domain by name

        Args:
            account_id: Account ID
            domain: Domain name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/domains/{domain}"),
            path_params=[param[UUID]("account_id", account_id), param[str]("domain", domain)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Domain],
            error_mapper=get_domain_error_mapper,
            request_options=request_options,
        )

    def get_domains(
        self,
        account_id: UUID,
        *,
        dns_valid: bool | None = None,
        sending_type: SendingTypeGetDomainsOrStr | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedDomainsResponse, GetDomainsErrorBody]:
        """Returns a list of domains for the account

        Args:
            account_id: Account ID
            dns_valid: Filter results by DNS validation status
            sending_type: Filter results by sending type
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/domains"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[bool | None]("dns_valid", dns_valid),
                param[SendingTypeGetDomainsOrStr | None]("sending_type", sending_type),
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[PaginatedDomainsResponse],
            error_mapper=get_domains_error_mapper,
            request_options=request_options,
        )

    def update_domain(
        self,
        account_id: UUID,
        domain: str,
        body: UpdateDomainRequest | UpdateDomainRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Domain, UpdateDomainErrorBody]:
        """Updates DNS domain settings such as custom subdomains and DKIM rotation interval.

        Args:
            account_id: Account ID
            domain: Domain name
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/accounts/{account_id}/domains/{domain}"),
            path_params=[param[UUID]("account_id", account_id), param[str]("domain", domain)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateDomainRequest | UpdateDomainRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Domain],
            error_mapper=update_domain_error_mapper,
            request_options=request_options,
        )


class AsyncDomainsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def check_domain_dns(
        self, account_id: UUID, domain: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Domain, CheckDomainDnsErrorBody]:
        """Triggers a DNS validation check for the domain. If the domain was checked within the last 60 seconds, the
        cached validation result is returned instead of performing a fresh lookup.

        Args:
            account_id: Account ID
            domain: Domain name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/accounts/{account_id}/domains/{domain}/check-dns"),
            path_params=[param[UUID]("account_id", account_id), param[str]("domain", domain)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Domain],
            error_mapper=check_domain_dns_error_mapper,
            request_options=request_options,
        )

    async def create_domain(
        self,
        account_id: UUID,
        body: CreateDomainRequest | CreateDomainRequestDict,
        *,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Domain, CreateDomainErrorBody]:
        """Creates a new domain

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
            url_template=self._server.default("/v2/accounts/{account_id}/domains"),
            path_params=[param[UUID]("account_id", account_id)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            body=json_body[CreateDomainRequest | CreateDomainRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Domain],
            error_mapper=create_domain_error_mapper,
            request_options=request_options,
        )

    async def delete_domain(
        self, account_id: UUID, domain: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SuccessResponse, DeleteDomainErrorBody]:
        """Deletes a domain

        Args:
            account_id: Account ID
            domain: Domain name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/accounts/{account_id}/domains/{domain}"),
            path_params=[param[UUID]("account_id", account_id), param[str]("domain", domain)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.bearer_auth),
            decoder=async_json_decoder[SuccessResponse],
            error_mapper=delete_domain_error_mapper,
            request_options=request_options,
        )

    async def get_domain(
        self, account_id: UUID, domain: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Domain, GetDomainErrorBody]:
        """Returns a specific domain by name

        Args:
            account_id: Account ID
            domain: Domain name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/domains/{domain}"),
            path_params=[param[UUID]("account_id", account_id), param[str]("domain", domain)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Domain],
            error_mapper=get_domain_error_mapper,
            request_options=request_options,
        )

    async def get_domains(
        self,
        account_id: UUID,
        *,
        dns_valid: bool | None = None,
        sending_type: SendingTypeGetDomainsOrStr | None = None,
        limit: int | None = 100,
        after: str | None = None,
        before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedDomainsResponse, GetDomainsErrorBody]:
        """Returns a list of domains for the account

        Args:
            account_id: Account ID
            dns_valid: Filter results by DNS validation status
            sending_type: Filter results by sending type
            limit: Maximum number of items to return (1-100)
            after: Pagination cursor for the next page. Provide the value provided in ``next_cursor`` from the response.
            before: Pagination cursor for the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/accounts/{account_id}/domains"),
            path_params=[param[UUID]("account_id", account_id)],
            query_params=[
                param[bool | None]("dns_valid", dns_valid),
                param[SendingTypeGetDomainsOrStr | None]("sending_type", sending_type),
                param[int | None]("limit", limit),
                param[str | None]("after", after),
                param[str | None]("before", before),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[PaginatedDomainsResponse],
            error_mapper=get_domains_error_mapper,
            request_options=request_options,
        )

    async def update_domain(
        self,
        account_id: UUID,
        domain: str,
        body: UpdateDomainRequest | UpdateDomainRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Domain, UpdateDomainErrorBody]:
        """Updates DNS domain settings such as custom subdomains and DKIM rotation interval.

        Args:
            account_id: Account ID
            domain: Domain name
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/accounts/{account_id}/domains/{domain}"),
            path_params=[param[UUID]("account_id", account_id), param[str]("domain", domain)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateDomainRequest | UpdateDomainRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Domain],
            error_mapper=update_domain_error_mapper,
            request_options=request_options,
        )
