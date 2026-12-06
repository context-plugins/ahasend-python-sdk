<!-- Generated file — do not edit; regenerated with the SDK. -->

# Subaccounts — operations

Accessor: `client.subaccounts` · Source: `ahasend/apis/subaccounts.py` · 14 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.subaccounts.create_sub_account

- **Route**: `POST /v2/accounts/{account_id}/sub-accounts`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def create_sub_account(account_id: UUID, body: CreateSubAccountRequest | CreateSubAccountRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `body`
- **Params**: `account_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `SubAccount`
- **Returns (raw)**: `ApiResult[SubAccount, CreateSubAccountErrorBody]`
- **Error**: `CreateSubAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 422, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateSubAccountRequest` | `ahasend/models/create_sub_account_request.py` |
| `CreateSubAccountRequestDict` | `ahasend/models/create_sub_account_request.py` |
| `SubAccount` | `ahasend/models/sub_account.py` |
| `CreateSubAccountErrorBody` | `ahasend/errors/create_sub_account_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.subaccounts.create_sub_account_api_key

- **Route**: `POST /v2/accounts/{account_id}/sub-accounts/{sub_account_id}/api-keys`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def create_sub_account_api_key(account_id: UUID, sub_account_id: UUID, body: CreateApiKeyRequest | CreateApiKeyRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `sub_account_id`, `body`
- **Params**: `account_id` — path · `sub_account_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `V2AccountsSubAccountsApiKeysResponse`
- **Returns (raw)**: `ApiResult[V2AccountsSubAccountsApiKeysResponse, CreateSubAccountApiKeyErrorBody]`
- **Error**: `CreateSubAccountApiKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 422, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateApiKeyRequest` | `ahasend/models/create_api_key_request.py` |
| `CreateApiKeyRequestDict` | `ahasend/models/create_api_key_request.py` |
| `V2AccountsSubAccountsApiKeysResponse` | `ahasend/models/v2_accounts_sub_accounts_api_keys_response.py` |
| `CreateSubAccountApiKeyErrorBody` | `ahasend/errors/create_sub_account_api_key_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.subaccounts.delete_sub_account

- **Route**: `DELETE /v2/accounts/{account_id}/sub-accounts/{sub_account_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def delete_sub_account(account_id: UUID, sub_account_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `sub_account_id`
- **Params**: `account_id` — path · `sub_account_id` — path
- **Returns (parsed)**: `SuccessResponse`
- **Returns (raw)**: `ApiResult[SuccessResponse, DeleteSubAccountErrorBody]`
- **Error**: `DeleteSubAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuccessResponse` | `ahasend/models/success_response.py` |
| `DeleteSubAccountErrorBody` | `ahasend/errors/delete_sub_account_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.subaccounts.delete_sub_account_api_key

- **Route**: `DELETE /v2/accounts/{account_id}/sub-accounts/{sub_account_id}/api-keys/{key_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def delete_sub_account_api_key(account_id: UUID, sub_account_id: UUID, key_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `sub_account_id`, `key_id`
- **Params**: `account_id` — path · `sub_account_id` — path · `key_id` — path
- **Returns (parsed)**: `SuccessResponse`
- **Returns (raw)**: `ApiResult[SuccessResponse, DeleteSubAccountApiKeyErrorBody]`
- **Error**: `DeleteSubAccountApiKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuccessResponse` | `ahasend/models/success_response.py` |
| `DeleteSubAccountApiKeyErrorBody` | `ahasend/errors/delete_sub_account_api_key_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.subaccounts.get_sub_account

- **Route**: `GET /v2/accounts/{account_id}/sub-accounts/{sub_account_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_sub_account(account_id: UUID, sub_account_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `sub_account_id`
- **Params**: `account_id` — path · `sub_account_id` — path
- **Returns (parsed)**: `SubAccount`
- **Returns (raw)**: `ApiResult[SubAccount, GetSubAccountErrorBody]`
- **Error**: `GetSubAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubAccount` | `ahasend/models/sub_account.py` |
| `GetSubAccountErrorBody` | `ahasend/errors/get_sub_account_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.subaccounts.get_sub_account_api_key

- **Route**: `GET /v2/accounts/{account_id}/sub-accounts/{sub_account_id}/api-keys/{key_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_sub_account_api_key(account_id: UUID, sub_account_id: UUID, key_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `sub_account_id`, `key_id`
- **Params**: `account_id` — path · `sub_account_id` — path · `key_id` — path
- **Returns (parsed)**: `ApiKey`
- **Returns (raw)**: `ApiResult[ApiKey, GetSubAccountApiKeyErrorBody]`
- **Error**: `GetSubAccountApiKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiKey` | `ahasend/models/api_key.py` |
| `GetSubAccountApiKeyErrorBody` | `ahasend/errors/get_sub_account_api_key_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.subaccounts.get_sub_accounts_usage

- **Route**: `GET /v2/accounts/{account_id}/sub-accounts/usage`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_sub_accounts_usage(account_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path
- **Returns (parsed)**: `SubAccountUsageResponse`
- **Returns (raw)**: `ApiResult[SubAccountUsageResponse, GetSubAccountsUsageErrorBody]`
- **Error**: `GetSubAccountsUsageErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubAccountUsageResponse` | `ahasend/models/sub_account_usage_response.py` |
| `GetSubAccountsUsageErrorBody` | `ahasend/errors/get_sub_accounts_usage_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.subaccounts.list_sub_account_api_keys

- **Route**: `GET /v2/accounts/{account_id}/sub-accounts/{sub_account_id}/api-keys`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def list_sub_account_api_keys(account_id: UUID, sub_account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `sub_account_id`
- **Params**: `account_id` — path · `sub_account_id` — path · `limit` — query · `after` — query · `before` — query
- **Returns (parsed)**: `PaginatedApiKeysResponse`
- **Returns (raw)**: `ApiResult[PaginatedApiKeysResponse, ListSubAccountApiKeysErrorBody]`
- **Error**: `ListSubAccountApiKeysErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaginatedApiKeysResponse` | `ahasend/models/paginated_api_keys_response.py` |
| `ListSubAccountApiKeysErrorBody` | `ahasend/errors/list_sub_account_api_keys_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.subaccounts.list_sub_accounts

- **Route**: `GET /v2/accounts/{account_id}/sub-accounts`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def list_sub_accounts(account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path · `limit` — query · `after` — query · `before` — query
- **Returns (parsed)**: `PaginatedSubAccountsResponse`
- **Returns (raw)**: `ApiResult[PaginatedSubAccountsResponse, ListSubAccountsErrorBody]`
- **Error**: `ListSubAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaginatedSubAccountsResponse` | `ahasend/models/paginated_sub_accounts_response.py` |
| `ListSubAccountsErrorBody` | `ahasend/errors/list_sub_accounts_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.subaccounts.suspend_sub_account

- **Route**: `POST /v2/accounts/{account_id}/sub-accounts/{sub_account_id}/suspend`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def suspend_sub_account(account_id: UUID, sub_account_id: UUID, body: SuspendSubAccountRequest | SuspendSubAccountRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `sub_account_id`, `body`
- **Params**: `account_id` — path · `sub_account_id` — path · `body` — JSON body
- **Returns (parsed)**: `SubAccount`
- **Returns (raw)**: `ApiResult[SubAccount, SuspendSubAccountErrorBody]`
- **Error**: `SuspendSubAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuspendSubAccountRequest` | `ahasend/models/suspend_sub_account_request.py` |
| `SuspendSubAccountRequestDict` | `ahasend/models/suspend_sub_account_request.py` |
| `SubAccount` | `ahasend/models/sub_account.py` |
| `SuspendSubAccountErrorBody` | `ahasend/errors/suspend_sub_account_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.subaccounts.unpause_sub_account_domain

- **Route**: `POST /v2/accounts/{account_id}/sub-accounts/{sub_account_id}/domains/{domain}/unpause`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def unpause_sub_account_domain(account_id: UUID, sub_account_id: UUID, domain: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `sub_account_id`, `domain`
- **Params**: `account_id` — path · `sub_account_id` — path · `domain` — path
- **Returns (parsed)**: `Domain`
- **Returns (raw)**: `ApiResult[Domain, UnpauseSubAccountDomainErrorBody]`
- **Error**: `UnpauseSubAccountDomainErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Domain` | `ahasend/models/domain.py` |
| `UnpauseSubAccountDomainErrorBody` | `ahasend/errors/unpause_sub_account_domain_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.subaccounts.unsuspend_sub_account

- **Route**: `POST /v2/accounts/{account_id}/sub-accounts/{sub_account_id}/unsuspend`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def unsuspend_sub_account(account_id: UUID, sub_account_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `sub_account_id`
- **Params**: `account_id` — path · `sub_account_id` — path
- **Returns (parsed)**: `SubAccount`
- **Returns (raw)**: `ApiResult[SubAccount, UnsuspendSubAccountErrorBody]`
- **Error**: `UnsuspendSubAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubAccount` | `ahasend/models/sub_account.py` |
| `UnsuspendSubAccountErrorBody` | `ahasend/errors/unsuspend_sub_account_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.subaccounts.update_sub_account

- **Route**: `PUT /v2/accounts/{account_id}/sub-accounts/{sub_account_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def update_sub_account(account_id: UUID, sub_account_id: UUID, body: UpdateSubAccountRequestUpdateSubAccountAnyOf | UpdateSubAccountRequestUpdateSubAccountAnyOfDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `sub_account_id`, `body`
- **Params**: `account_id` — path · `sub_account_id` — path · `body` — JSON body
- **Returns (parsed)**: `SubAccount`
- **Returns (raw)**: `ApiResult[SubAccount, UpdateSubAccountErrorBody]`
- **Error**: `UpdateSubAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateSubAccountRequestUpdateSubAccountAnyOf` | `ahasend/models/unions/update_sub_account_request_update_sub_account_any_of.py` |
| `UpdateSubAccountRequestUpdateSubAccountAnyOfDict` | `ahasend/models/unions/update_sub_account_request_update_sub_account_any_of.py` |
| `SubAccount` | `ahasend/models/sub_account.py` |
| `UpdateSubAccountErrorBody` | `ahasend/errors/update_sub_account_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.subaccounts.update_sub_account_api_key

- **Route**: `PUT /v2/accounts/{account_id}/sub-accounts/{sub_account_id}/api-keys/{key_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def update_sub_account_api_key(account_id: UUID, sub_account_id: UUID, key_id: UUID, body: UpdateApiKeyRequestUpdateApiKeyAnyOf | UpdateApiKeyRequestUpdateApiKeyAnyOfDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `sub_account_id`, `key_id`, `body`
- **Params**: `account_id` — path · `sub_account_id` — path · `key_id` — path · `body` — JSON body
- **Returns (parsed)**: `ApiKey`
- **Returns (raw)**: `ApiResult[ApiKey, UpdateSubAccountApiKeyErrorBody]`
- **Error**: `UpdateSubAccountApiKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateApiKeyRequestUpdateApiKeyAnyOf` | `ahasend/models/unions/update_api_key_request_update_api_key_any_of.py` |
| `UpdateApiKeyRequestUpdateApiKeyAnyOfDict` | `ahasend/models/unions/update_api_key_request_update_api_key_any_of.py` |
| `ApiKey` | `ahasend/models/api_key.py` |
| `UpdateSubAccountApiKeyErrorBody` | `ahasend/errors/update_sub_account_api_key_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

