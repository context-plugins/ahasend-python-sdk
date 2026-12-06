<!-- Generated file — do not edit; regenerated with the SDK. -->

# CampaignTemplates — operations

Accessor: `client.campaign_templates` · Source: `ahasend/apis/campaign_templates.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.campaign_templates.create_campaign_template

- **Route**: `POST /v2/accounts/{account_id}/campaign-templates`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def create_campaign_template(account_id: UUID, body: CreateCampaignTemplateRequest | CreateCampaignTemplateRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `body`
- **Params**: `account_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `CampaignTemplate`
- **Returns (raw)**: `ApiResult[CampaignTemplate, CreateCampaignTemplateErrorBody]`
- **Error**: `CreateCampaignTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 409, 422, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateCampaignTemplateRequest` | `ahasend/models/create_campaign_template_request.py` |
| `CreateCampaignTemplateRequestDict` | `ahasend/models/create_campaign_template_request.py` |
| `CampaignTemplate` | `ahasend/models/campaign_template.py` |
| `CreateCampaignTemplateErrorBody` | `ahasend/errors/create_campaign_template_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.campaign_templates.delete_campaign_template

- **Route**: `DELETE /v2/accounts/{account_id}/campaign-templates/{template_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def delete_campaign_template(account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `template_id`
- **Params**: `account_id` — path · `template_id` — path
- **Returns (parsed)**: `SuccessResponse`
- **Returns (raw)**: `ApiResult[SuccessResponse, DeleteCampaignTemplateErrorBody]`
- **Error**: `DeleteCampaignTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuccessResponse` | `ahasend/models/success_response.py` |
| `DeleteCampaignTemplateErrorBody` | `ahasend/errors/delete_campaign_template_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.campaign_templates.get_campaign_template

- **Route**: `GET /v2/accounts/{account_id}/campaign-templates/{template_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_campaign_template(account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `template_id`
- **Params**: `account_id` — path · `template_id` — path
- **Returns (parsed)**: `CampaignTemplate`
- **Returns (raw)**: `ApiResult[CampaignTemplate, GetCampaignTemplateErrorBody]`
- **Error**: `GetCampaignTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CampaignTemplate` | `ahasend/models/campaign_template.py` |
| `GetCampaignTemplateErrorBody` | `ahasend/errors/get_campaign_template_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.campaign_templates.list_campaign_templates

- **Route**: `GET /v2/accounts/{account_id}/campaign-templates`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def list_campaign_templates(account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path · `limit` — query · `after` — query · `before` — query
- **Returns (parsed)**: `PaginatedCampaignTemplatesResponse`
- **Returns (raw)**: `ApiResult[PaginatedCampaignTemplatesResponse, ListCampaignTemplatesErrorBody]`
- **Error**: `ListCampaignTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaginatedCampaignTemplatesResponse` | `ahasend/models/paginated_campaign_templates_response.py` |
| `ListCampaignTemplatesErrorBody` | `ahasend/errors/list_campaign_templates_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.campaign_templates.update_campaign_template

- **Route**: `PUT /v2/accounts/{account_id}/campaign-templates/{template_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def update_campaign_template(account_id: UUID, template_id: UUID, body: UpdateCampaignTemplateRequest | UpdateCampaignTemplateRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `template_id`, `body`
- **Params**: `account_id` — path · `template_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `CampaignTemplate`
- **Returns (raw)**: `ApiResult[CampaignTemplate, UpdateCampaignTemplateErrorBody]`
- **Error**: `UpdateCampaignTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 422, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateCampaignTemplateRequest` | `ahasend/models/update_campaign_template_request.py` |
| `UpdateCampaignTemplateRequestDict` | `ahasend/models/update_campaign_template_request.py` |
| `CampaignTemplate` | `ahasend/models/campaign_template.py` |
| `UpdateCampaignTemplateErrorBody` | `ahasend/errors/update_campaign_template_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

