<!-- Generated file — do not edit; regenerated with the SDK. -->

# ApiKeys — operations

Accessor: `client.api_keys` · Source: `ahasend/apis/api_keys.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.api_keys.create_api_key

- **Route**: `POST /v2/accounts/{account_id}/api-keys`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def create_api_key(account_id: UUID, body: CreateApiKeyRequest | CreateApiKeyRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `body`
- **Params**: `account_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `V2AccountsApiKeysResponse`
- **Returns (raw)**: `ApiResult[V2AccountsApiKeysResponse, CreateApiKeyErrorBody]`
- **Error**: `CreateApiKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 409, 422, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateApiKeyRequest` | `ahasend/models/create_api_key_request.py` |
| `CreateApiKeyRequestDict` | `ahasend/models/create_api_key_request.py` |
| `V2AccountsApiKeysResponse` | `ahasend/models/v2_accounts_api_keys_response.py` |
| `CreateApiKeyErrorBody` | `ahasend/errors/create_api_key_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.api_keys.delete_api_key

- **Route**: `DELETE /v2/accounts/{account_id}/api-keys/{key_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def delete_api_key(account_id: UUID, key_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `key_id`
- **Params**: `account_id` — path · `key_id` — path
- **Returns (parsed)**: `SuccessResponse`
- **Returns (raw)**: `ApiResult[SuccessResponse, DeleteApiKeyErrorBody]`
- **Error**: `DeleteApiKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuccessResponse` | `ahasend/models/success_response.py` |
| `DeleteApiKeyErrorBody` | `ahasend/errors/delete_api_key_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.api_keys.get_api_key

- **Route**: `GET /v2/accounts/{account_id}/api-keys/{key_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_api_key(account_id: UUID, key_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `key_id`
- **Params**: `account_id` — path · `key_id` — path
- **Returns (parsed)**: `ApiKey`
- **Returns (raw)**: `ApiResult[ApiKey, GetApiKeyErrorBody]`
- **Error**: `GetApiKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiKey` | `ahasend/models/api_key.py` |
| `GetApiKeyErrorBody` | `ahasend/errors/get_api_key_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.api_keys.get_api_keys

- **Route**: `GET /v2/accounts/{account_id}/api-keys`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_api_keys(account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path · `limit` — query · `after` — query · `before` — query
- **Returns (parsed)**: `PaginatedApiKeysResponse`
- **Returns (raw)**: `ApiResult[PaginatedApiKeysResponse, GetApiKeysErrorBody]`
- **Error**: `GetApiKeysErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaginatedApiKeysResponse` | `ahasend/models/paginated_api_keys_response.py` |
| `GetApiKeysErrorBody` | `ahasend/errors/get_api_keys_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.api_keys.update_api_key

- **Route**: `PUT /v2/accounts/{account_id}/api-keys/{key_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def update_api_key(account_id: UUID, key_id: UUID, body: UpdateApiKeyRequestUpdateApiKeyAnyOf | UpdateApiKeyRequestUpdateApiKeyAnyOfDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `key_id`, `body`
- **Params**: `account_id` — path · `key_id` — path · `body` — JSON body
- **Returns (parsed)**: `ApiKey`
- **Returns (raw)**: `ApiResult[ApiKey, UpdateApiKeyErrorBody]`
- **Error**: `UpdateApiKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateApiKeyRequestUpdateApiKeyAnyOf` | `ahasend/models/unions/update_api_key_request_update_api_key_any_of.py` |
| `UpdateApiKeyRequestUpdateApiKeyAnyOfDict` | `ahasend/models/unions/update_api_key_request_update_api_key_any_of.py` |
| `ApiKey` | `ahasend/models/api_key.py` |
| `UpdateApiKeyErrorBody` | `ahasend/errors/update_api_key_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

