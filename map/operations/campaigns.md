<!-- Generated file — do not edit; regenerated with the SDK. -->

# Campaigns — operations

Accessor: `client.campaigns` · Source: `ahasend/apis/campaigns.py` · 11 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.campaigns.create_campaign

- **Route**: `POST /v2/accounts/{account_id}/campaigns`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def create_campaign(account_id: UUID, body: CreateCampaignRequest | CreateCampaignRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `body`
- **Params**: `account_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `Campaign`
- **Returns (raw)**: `ApiResult[Campaign, CreateCampaignErrorBody]`
- **Error**: `CreateCampaignErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 409, 422, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateCampaignRequest` | `ahasend/models/create_campaign_request.py` |
| `CreateCampaignRequestDict` | `ahasend/models/create_campaign_request.py` |
| `Campaign` | `ahasend/models/campaign.py` |
| `CreateCampaignErrorBody` | `ahasend/errors/create_campaign_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.campaigns.delete_campaign

- **Route**: `DELETE /v2/accounts/{account_id}/campaigns/{campaign_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def delete_campaign(account_id: UUID, campaign_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `campaign_id`
- **Params**: `account_id` — path · `campaign_id` — path
- **Returns (parsed)**: `SuccessResponse`
- **Returns (raw)**: `ApiResult[SuccessResponse, DeleteCampaignErrorBody]`
- **Error**: `DeleteCampaignErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuccessResponse` | `ahasend/models/success_response.py` |
| `DeleteCampaignErrorBody` | `ahasend/errors/delete_campaign_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.campaigns.duplicate_campaign

- **Route**: `POST /v2/accounts/{account_id}/campaigns/{campaign_id}/duplicate`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def duplicate_campaign(account_id: UUID, campaign_id: UUID, *, idempotency_key: str | None = None, body: DuplicateCampaignRequest | DuplicateCampaignRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `campaign_id`
- **Params**: `account_id` — path · `campaign_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `Campaign`
- **Returns (raw)**: `ApiResult[Campaign, DuplicateCampaignErrorBody]`
- **Error**: `DuplicateCampaignErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 422, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DuplicateCampaignRequest` | `ahasend/models/duplicate_campaign_request.py` |
| `DuplicateCampaignRequestDict` | `ahasend/models/duplicate_campaign_request.py` |
| `Campaign` | `ahasend/models/campaign.py` |
| `DuplicateCampaignErrorBody` | `ahasend/errors/duplicate_campaign_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.campaigns.get_campaign

- **Route**: `GET /v2/accounts/{account_id}/campaigns/{campaign_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_campaign(account_id: UUID, campaign_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `campaign_id`
- **Params**: `account_id` — path · `campaign_id` — path
- **Returns (parsed)**: `Campaign`
- **Returns (raw)**: `ApiResult[Campaign, GetCampaignErrorBody]`
- **Error**: `GetCampaignErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Campaign` | `ahasend/models/campaign.py` |
| `GetCampaignErrorBody` | `ahasend/errors/get_campaign_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.campaigns.get_campaign_stats

- **Route**: `GET /v2/accounts/{account_id}/campaigns/{campaign_id}/stats`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_campaign_stats(account_id: UUID, campaign_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `campaign_id`
- **Params**: `account_id` — path · `campaign_id` — path
- **Returns (parsed)**: `CampaignStats`
- **Returns (raw)**: `ApiResult[CampaignStats, GetCampaignStatsErrorBody]`
- **Error**: `GetCampaignStatsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CampaignStats` | `ahasend/models/campaign_stats.py` |
| `GetCampaignStatsErrorBody` | `ahasend/errors/get_campaign_stats_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.campaigns.list_campaign_recipients

- **Route**: `GET /v2/accounts/{account_id}/campaigns/{campaign_id}/recipients`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def list_campaign_recipients(account_id: UUID, campaign_id: UUID, *, status: str | None = None, bounce_classification: str | None = None, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `campaign_id`
- **Params**: `account_id` — path · `campaign_id` — path · `status` — query · `bounce_classification` — query · `limit` — query · `after` — query · `before` — query
- **Returns (parsed)**: `PaginatedCampaignRecipientsResponse`
- **Returns (raw)**: `ApiResult[PaginatedCampaignRecipientsResponse, ListCampaignRecipientsErrorBody]`
- **Error**: `ListCampaignRecipientsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaginatedCampaignRecipientsResponse` | `ahasend/models/paginated_campaign_recipients_response.py` |
| `ListCampaignRecipientsErrorBody` | `ahasend/errors/list_campaign_recipients_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.campaigns.list_campaigns

- **Route**: `GET /v2/accounts/{account_id}/campaigns`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def list_campaigns(account_id: UUID, *, status: CampaignStatusOrStr | None = None, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path · `status` — query · `limit` — query · `after` — query · `before` — query
- **Returns (parsed)**: `PaginatedCampaignsResponse`
- **Returns (raw)**: `ApiResult[PaginatedCampaignsResponse, ListCampaignsErrorBody]`
- **Error**: `ListCampaignsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CampaignStatusOrStr` | `ahasend/models/enums/campaign_status.py` |
| `PaginatedCampaignsResponse` | `ahasend/models/paginated_campaigns_response.py` |
| `ListCampaignsErrorBody` | `ahasend/errors/list_campaigns_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.campaigns.send_campaign

- **Route**: `POST /v2/accounts/{account_id}/campaigns/{campaign_id}/send`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def send_campaign(account_id: UUID, campaign_id: UUID, *, idempotency_key: str | None = None, body: SendCampaignRequest | SendCampaignRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `campaign_id`
- **Params**: `account_id` — path · `campaign_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `CampaignSend`
- **Returns (raw)**: `ApiResult[CampaignSend, SendCampaignErrorBody]`
- **Error**: `SendCampaignErrorBody` — **Case A (typed)**
- **Error arms**: `CampaignNotReady` [400] · `ErrorResponse` [401, 403, 404, 409, 422, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SendCampaignRequest` | `ahasend/models/send_campaign_request.py` |
| `SendCampaignRequestDict` | `ahasend/models/send_campaign_request.py` |
| `CampaignSend` | `ahasend/models/campaign_send.py` |
| `SendCampaignErrorBody` | `ahasend/errors/send_campaign_error.py` |
| `CampaignNotReady` | `ahasend/models/campaign_not_ready.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.campaigns.test_campaign

- **Route**: `POST /v2/accounts/{account_id}/campaigns/{campaign_id}/test`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def test_campaign(account_id: UUID, campaign_id: UUID, body: TestCampaignRequest | TestCampaignRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `campaign_id`, `body`
- **Params**: `account_id` — path · `campaign_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `CampaignTest`
- **Returns (raw)**: `ApiResult[CampaignTest, TestCampaignErrorBody]`
- **Error**: `TestCampaignErrorBody` — **Case A (typed)**
- **Error arms**: `CampaignNotReady` [400] · `ErrorResponse` [401, 403, 404, 409, 422, 429, 500, 502, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TestCampaignRequest` | `ahasend/models/test_campaign_request.py` |
| `TestCampaignRequestDict` | `ahasend/models/test_campaign_request.py` |
| `CampaignTest` | `ahasend/models/campaign_test.py` |
| `TestCampaignErrorBody` | `ahasend/errors/test_campaign_error.py` |
| `CampaignNotReady` | `ahasend/models/campaign_not_ready.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.campaigns.unschedule_campaign

- **Route**: `POST /v2/accounts/{account_id}/campaigns/{campaign_id}/unschedule`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def unschedule_campaign(account_id: UUID, campaign_id: UUID, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `campaign_id`
- **Params**: `account_id` — path · `campaign_id` — path · `idempotency_key` — header `Idempotency-Key`
- **Returns (parsed)**: `Campaign`
- **Returns (raw)**: `ApiResult[Campaign, UnscheduleCampaignErrorBody]`
- **Error**: `UnscheduleCampaignErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 422, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Campaign` | `ahasend/models/campaign.py` |
| `UnscheduleCampaignErrorBody` | `ahasend/errors/unschedule_campaign_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.campaigns.update_campaign

- **Route**: `PUT /v2/accounts/{account_id}/campaigns/{campaign_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def update_campaign(account_id: UUID, campaign_id: UUID, body: UpdateCampaignRequest | UpdateCampaignRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `campaign_id`, `body`
- **Params**: `account_id` — path · `campaign_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `Campaign`
- **Returns (raw)**: `ApiResult[Campaign, UpdateCampaignErrorBody]`
- **Error**: `UpdateCampaignErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 422, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateCampaignRequest` | `ahasend/models/update_campaign_request.py` |
| `UpdateCampaignRequestDict` | `ahasend/models/update_campaign_request.py` |
| `Campaign` | `ahasend/models/campaign.py` |
| `UpdateCampaignErrorBody` | `ahasend/errors/update_campaign_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

