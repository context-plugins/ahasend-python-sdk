<!-- Generated file — do not edit; regenerated with the SDK. -->

# Accounts — operations

Accessor: `client.accounts` · Source: `ahasend/apis/accounts.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.accounts.add_account_member

- **Route**: `POST /v2/accounts/{account_id}/members`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def add_account_member(account_id: UUID, body: AddMemberRequest | AddMemberRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `body`
- **Params**: `account_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `UserAccount`
- **Returns (raw)**: `ApiResult[UserAccount, AddAccountMemberErrorBody]`
- **Error**: `AddAccountMemberErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 409, 422, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AddMemberRequest` | `ahasend/models/add_member_request.py` |
| `AddMemberRequestDict` | `ahasend/models/add_member_request.py` |
| `UserAccount` | `ahasend/models/user_account.py` |
| `AddAccountMemberErrorBody` | `ahasend/errors/add_account_member_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.accounts.get_account

- **Route**: `GET /v2/accounts/{account_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_account(account_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path
- **Returns (parsed)**: `Account`
- **Returns (raw)**: `ApiResult[Account, GetAccountErrorBody]`
- **Error**: `GetAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Account` | `ahasend/models/account.py` |
| `GetAccountErrorBody` | `ahasend/errors/get_account_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.accounts.get_account_members

- **Route**: `GET /v2/accounts/{account_id}/members`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_account_members(account_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path
- **Returns (parsed)**: `AccountMembersResponse`
- **Returns (raw)**: `ApiResult[AccountMembersResponse, GetAccountMembersErrorBody]`
- **Error**: `GetAccountMembersErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccountMembersResponse` | `ahasend/models/account_members_response.py` |
| `GetAccountMembersErrorBody` | `ahasend/errors/get_account_members_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.accounts.remove_account_member

- **Route**: `DELETE /v2/accounts/{account_id}/members/{user_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def remove_account_member(account_id: UUID, user_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `user_id`
- **Params**: `account_id` — path · `user_id` — path
- **Returns (parsed)**: `SuccessResponse`
- **Returns (raw)**: `ApiResult[SuccessResponse, RemoveAccountMemberErrorBody]`
- **Error**: `RemoveAccountMemberErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuccessResponse` | `ahasend/models/success_response.py` |
| `RemoveAccountMemberErrorBody` | `ahasend/errors/remove_account_member_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.accounts.update_account

- **Route**: `PUT /v2/accounts/{account_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def update_account(account_id: UUID, body: UpdateAccountRequest | UpdateAccountRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `body`
- **Params**: `account_id` — path · `body` — JSON body
- **Returns (parsed)**: `Account`
- **Returns (raw)**: `ApiResult[Account, UpdateAccountErrorBody]`
- **Error**: `UpdateAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateAccountRequest` | `ahasend/models/update_account_request.py` |
| `UpdateAccountRequestDict` | `ahasend/models/update_account_request.py` |
| `Account` | `ahasend/models/account.py` |
| `UpdateAccountErrorBody` | `ahasend/errors/update_account_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

