<!-- Generated file — do not edit; regenerated with the SDK. -->

# Suppressions — operations

Accessor: `client.suppressions` · Source: `ahasend/apis/suppressions.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.suppressions.create_suppression

- **Route**: `POST /v2/accounts/{account_id}/suppressions`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def create_suppression(account_id: UUID, body: CreateSuppressionRequest | CreateSuppressionRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `body`
- **Params**: `account_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `CreateSuppressionResponse`
- **Returns (raw)**: `ApiResult[CreateSuppressionResponse, CreateSuppressionErrorBody]`
- **Error**: `CreateSuppressionErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 409, 422, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateSuppressionRequest` | `ahasend/models/create_suppression_request.py` |
| `CreateSuppressionRequestDict` | `ahasend/models/create_suppression_request.py` |
| `CreateSuppressionResponse` | `ahasend/models/create_suppression_response.py` |
| `CreateSuppressionErrorBody` | `ahasend/errors/create_suppression_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.suppressions.delete_all_suppressions

- **Route**: `DELETE /v2/accounts/{account_id}/suppressions/all`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def delete_all_suppressions(account_id: UUID, *, domain: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path · `domain` — query
- **Returns (parsed)**: `SuccessResponse`
- **Returns (raw)**: `ApiResult[SuccessResponse, DeleteAllSuppressionsErrorBody]`
- **Error**: `DeleteAllSuppressionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuccessResponse` | `ahasend/models/success_response.py` |
| `DeleteAllSuppressionsErrorBody` | `ahasend/errors/delete_all_suppressions_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.suppressions.delete_suppression

- **Route**: `DELETE /v2/accounts/{account_id}/suppressions`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def delete_suppression(account_id: UUID, email: EmailStr, *, domain: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `email`
- **Params**: `account_id` — path · `email` — query · `domain` — query
- **Returns (parsed)**: `SuccessResponse`
- **Returns (raw)**: `ApiResult[SuccessResponse, DeleteSuppressionErrorBody]`
- **Error**: `DeleteSuppressionErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuccessResponse` | `ahasend/models/success_response.py` |
| `DeleteSuppressionErrorBody` | `ahasend/errors/delete_suppression_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.suppressions.get_suppressions

- **Route**: `GET /v2/accounts/{account_id}/suppressions`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_suppressions(account_id: UUID, *, domain: str | None = None, email: EmailStr | None = None, from_time: RFC3339DateTime | None = None, to_time: RFC3339DateTime | None = None, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path · `domain` — query · `email` — query · `from_time` — query · `to_time` — query · `limit` — query · `after` — query · `before` — query
- **Returns (parsed)**: `PaginatedSuppressionsResponse`
- **Returns (raw)**: `ApiResult[PaginatedSuppressionsResponse, GetSuppressionsErrorBody]`
- **Error**: `GetSuppressionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaginatedSuppressionsResponse` | `ahasend/models/paginated_suppressions_response.py` |
| `GetSuppressionsErrorBody` | `ahasend/errors/get_suppressions_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

