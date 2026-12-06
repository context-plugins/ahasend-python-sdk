<!-- Generated file — do not edit; regenerated with the SDK. -->

# EmailApi — operations

Accessor: `client.email_api` · Source: `ahasend/apis/email_api.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.email_api.send_email

- **Route**: `POST /email/send`
- **Auth**: `api_key`
- **Server**: `default_aha_send_email_api`
- **Signature**: `def send_email(body: Email | EmailDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SuccessfulResponse`
- **Returns (raw)**: `ApiResult[SuccessfulResponse, SendEmailErrorBody]`
- **Error**: `SendEmailErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestResponse` [400] · `AccessDeniedResponse` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Email` | `ahasend/models/email.py` |
| `EmailDict` | `ahasend/models/email.py` |
| `SuccessfulResponse` | `ahasend/models/successful_response.py` |
| `SendEmailErrorBody` | `ahasend/errors/send_email_error.py` |
| `BadRequestResponse` | `ahasend/models/bad_request_response.py` |
| `AccessDeniedResponse` | `ahasend/models/access_denied_response.py` |

