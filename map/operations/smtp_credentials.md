<!-- Generated file — do not edit; regenerated with the SDK. -->

# SmtpCredentials — operations

Accessor: `client.smtp_credentials` · Source: `ahasend/apis/smtp_credentials.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.smtp_credentials.create_smtp_credential

- **Route**: `POST /v2/accounts/{account_id}/smtp-credentials`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def create_smtp_credential(account_id: UUID, body: CreateSmtpCredentialRequest | CreateSmtpCredentialRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `body`
- **Params**: `account_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `CreatedSmtpCredential`
- **Returns (raw)**: `ApiResult[CreatedSmtpCredential, CreateSmtpCredentialErrorBody]`
- **Error**: `CreateSmtpCredentialErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 409, 422, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateSmtpCredentialRequest` | `ahasend/models/create_smtp_credential_request.py` |
| `CreateSmtpCredentialRequestDict` | `ahasend/models/create_smtp_credential_request.py` |
| `CreatedSmtpCredential` | `ahasend/models/created_smtp_credential.py` |
| `CreateSmtpCredentialErrorBody` | `ahasend/errors/create_smtp_credential_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.smtp_credentials.delete_smtp_credential

- **Route**: `DELETE /v2/accounts/{account_id}/smtp-credentials/{smtp_credential_id}`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def delete_smtp_credential(account_id: UUID, smtp_credential_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `smtp_credential_id`
- **Params**: `account_id` — path · `smtp_credential_id` — path
- **Returns (parsed)**: `SuccessResponse`
- **Returns (raw)**: `ApiResult[SuccessResponse, DeleteSmtpCredentialErrorBody]`
- **Error**: `DeleteSmtpCredentialErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuccessResponse` | `ahasend/models/success_response.py` |
| `DeleteSmtpCredentialErrorBody` | `ahasend/errors/delete_smtp_credential_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.smtp_credentials.get_smtp_credential

- **Route**: `GET /v2/accounts/{account_id}/smtp-credentials/{smtp_credential_id}`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_smtp_credential(account_id: UUID, smtp_credential_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `smtp_credential_id`
- **Params**: `account_id` — path · `smtp_credential_id` — path
- **Returns (parsed)**: `SmtpCredential`
- **Returns (raw)**: `ApiResult[SmtpCredential, GetSmtpCredentialErrorBody]`
- **Error**: `GetSmtpCredentialErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SmtpCredential` | `ahasend/models/smtp_credential.py` |
| `GetSmtpCredentialErrorBody` | `ahasend/errors/get_smtp_credential_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.smtp_credentials.get_smtp_credentials

- **Route**: `GET /v2/accounts/{account_id}/smtp-credentials`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_smtp_credentials(account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path · `limit` — query · `after` — query · `before` — query
- **Returns (parsed)**: `PaginatedSmtpCredentialsResponse`
- **Returns (raw)**: `ApiResult[PaginatedSmtpCredentialsResponse, GetSmtpCredentialsErrorBody]`
- **Error**: `GetSmtpCredentialsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaginatedSmtpCredentialsResponse` | `ahasend/models/paginated_smtp_credentials_response.py` |
| `GetSmtpCredentialsErrorBody` | `ahasend/errors/get_smtp_credentials_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

