<!-- Generated file — do not edit; regenerated with the SDK. -->

# WebhooksApi — operations

Accessor: `client.webhooks_api` · Source: `ahasend/apis/webhooks_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.webhooks_api.create_webhook

- **Route**: `POST /v2/accounts/{account_id}/webhooks`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def create_webhook(account_id: UUID, body: CreateWebhookRequest | CreateWebhookRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `body`
- **Params**: `account_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `CreatedWebhook`
- **Returns (raw)**: `ApiResult[CreatedWebhook, CreateWebhookErrorBody]`
- **Error**: `CreateWebhookErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 409, 422, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateWebhookRequest` | `ahasend/models/create_webhook_request.py` |
| `CreateWebhookRequestDict` | `ahasend/models/create_webhook_request.py` |
| `CreatedWebhook` | `ahasend/models/created_webhook.py` |
| `CreateWebhookErrorBody` | `ahasend/errors/create_webhook_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.webhooks_api.delete_webhook

- **Route**: `DELETE /v2/accounts/{account_id}/webhooks/{webhook_id}`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def delete_webhook(account_id: UUID, webhook_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `webhook_id`
- **Params**: `account_id` — path · `webhook_id` — path
- **Returns (parsed)**: `SuccessResponse`
- **Returns (raw)**: `ApiResult[SuccessResponse, DeleteWebhookErrorBody]`
- **Error**: `DeleteWebhookErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuccessResponse` | `ahasend/models/success_response.py` |
| `DeleteWebhookErrorBody` | `ahasend/errors/delete_webhook_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.webhooks_api.get_webhook

- **Route**: `GET /v2/accounts/{account_id}/webhooks/{webhook_id}`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_webhook(account_id: UUID, webhook_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `webhook_id`
- **Params**: `account_id` — path · `webhook_id` — path
- **Returns (parsed)**: `Webhook`
- **Returns (raw)**: `ApiResult[Webhook, GetWebhookErrorBody]`
- **Error**: `GetWebhookErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Webhook` | `ahasend/models/webhook.py` |
| `GetWebhookErrorBody` | `ahasend/errors/get_webhook_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.webhooks_api.get_webhooks

- **Route**: `GET /v2/accounts/{account_id}/webhooks`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_webhooks(account_id: UUID, *, enabled: bool | None = None, on_reception: bool | None = None, on_delivered: bool | None = None, on_transient_error: bool | None = None, on_failed: bool | None = None, on_bounced: bool | None = None, on_suppressed: bool | None = None, on_opened: bool | None = None, on_clicked: bool | None = None, on_suppression_created: bool | None = None, on_dns_error: bool | None = None, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path · `enabled` — query · `on_reception` — query · `on_delivered` — query · `on_transient_error` — query · `on_failed` — query · `on_bounced` — query · `on_suppressed` — query · `on_opened` — query · `on_clicked` — query · `on_suppression_created` — query · `on_dns_error` — query · `limit` — query · `after` — query · `before` — query
- **Returns (parsed)**: `PaginatedWebhooksResponse`
- **Returns (raw)**: `ApiResult[PaginatedWebhooksResponse, GetWebhooksErrorBody]`
- **Error**: `GetWebhooksErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaginatedWebhooksResponse` | `ahasend/models/paginated_webhooks_response.py` |
| `GetWebhooksErrorBody` | `ahasend/errors/get_webhooks_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.webhooks_api.update_webhook

- **Route**: `PUT /v2/accounts/{account_id}/webhooks/{webhook_id}`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def update_webhook(account_id: UUID, webhook_id: UUID, body: UpdateWebhookRequest | UpdateWebhookRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `webhook_id`, `body`
- **Params**: `account_id` — path · `webhook_id` — path · `body` — JSON body
- **Returns (parsed)**: `Webhook`
- **Returns (raw)**: `ApiResult[Webhook, UpdateWebhookErrorBody]`
- **Error**: `UpdateWebhookErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateWebhookRequest` | `ahasend/models/update_webhook_request.py` |
| `UpdateWebhookRequestDict` | `ahasend/models/update_webhook_request.py` |
| `Webhook` | `ahasend/models/webhook.py` |
| `UpdateWebhookErrorBody` | `ahasend/errors/update_webhook_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

