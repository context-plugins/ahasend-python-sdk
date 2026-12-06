<!-- Generated file — do not edit; regenerated with the SDK. -->

# Domains — operations

Accessor: `client.domains` · Source: `ahasend/apis/domains.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.domains.check_domain_dns

- **Route**: `POST /v2/accounts/{account_id}/domains/{domain}/check-dns`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def check_domain_dns(account_id: UUID, domain: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `domain`
- **Params**: `account_id` — path · `domain` — path
- **Returns (parsed)**: `Domain`
- **Returns (raw)**: `ApiResult[Domain, CheckDomainDnsErrorBody]`
- **Error**: `CheckDomainDnsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 403, 404, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Domain` | `ahasend/models/domain.py` |
| `CheckDomainDnsErrorBody` | `ahasend/errors/check_domain_dns_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.domains.create_domain

- **Route**: `POST /v2/accounts/{account_id}/domains`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def create_domain(account_id: UUID, body: CreateDomainRequest | CreateDomainRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `body`
- **Params**: `account_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `Domain`
- **Returns (raw)**: `ApiResult[Domain, CreateDomainErrorBody]`
- **Error**: `CreateDomainErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 409, 422, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateDomainRequest` | `ahasend/models/create_domain_request.py` |
| `CreateDomainRequestDict` | `ahasend/models/create_domain_request.py` |
| `Domain` | `ahasend/models/domain.py` |
| `CreateDomainErrorBody` | `ahasend/errors/create_domain_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.domains.delete_domain

- **Route**: `DELETE /v2/accounts/{account_id}/domains/{domain}`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def delete_domain(account_id: UUID, domain: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `domain`
- **Params**: `account_id` — path · `domain` — path
- **Returns (parsed)**: `SuccessResponse`
- **Returns (raw)**: `ApiResult[SuccessResponse, DeleteDomainErrorBody]`
- **Error**: `DeleteDomainErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuccessResponse` | `ahasend/models/success_response.py` |
| `DeleteDomainErrorBody` | `ahasend/errors/delete_domain_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.domains.get_domain

- **Route**: `GET /v2/accounts/{account_id}/domains/{domain}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_domain(account_id: UUID, domain: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `domain`
- **Params**: `account_id` — path · `domain` — path
- **Returns (parsed)**: `Domain`
- **Returns (raw)**: `ApiResult[Domain, GetDomainErrorBody]`
- **Error**: `GetDomainErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Domain` | `ahasend/models/domain.py` |
| `GetDomainErrorBody` | `ahasend/errors/get_domain_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.domains.get_domains

- **Route**: `GET /v2/accounts/{account_id}/domains`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_domains(account_id: UUID, *, dns_valid: bool | None = None, sending_type: SendingTypeGetDomainsOrStr | None = None, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path · `dns_valid` — query · `sending_type` — query · `limit` — query · `after` — query · `before` — query
- **Returns (parsed)**: `PaginatedDomainsResponse`
- **Returns (raw)**: `ApiResult[PaginatedDomainsResponse, GetDomainsErrorBody]`
- **Error**: `GetDomainsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SendingTypeGetDomainsOrStr` | `ahasend/models/enums/sending_type_get_domains.py` |
| `PaginatedDomainsResponse` | `ahasend/models/paginated_domains_response.py` |
| `GetDomainsErrorBody` | `ahasend/errors/get_domains_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.domains.update_domain

- **Route**: `PUT /v2/accounts/{account_id}/domains/{domain}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def update_domain(account_id: UUID, domain: str, body: UpdateDomainRequest | UpdateDomainRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `domain`, `body`
- **Params**: `account_id` — path · `domain` — path · `body` — JSON body
- **Returns (parsed)**: `Domain`
- **Returns (raw)**: `ApiResult[Domain, UpdateDomainErrorBody]`
- **Error**: `UpdateDomainErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateDomainRequest` | `ahasend/models/update_domain_request.py` |
| `UpdateDomainRequestDict` | `ahasend/models/update_domain_request.py` |
| `Domain` | `ahasend/models/domain.py` |
| `UpdateDomainErrorBody` | `ahasend/errors/update_domain_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

