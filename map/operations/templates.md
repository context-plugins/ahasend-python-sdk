<!-- Generated file — do not edit; regenerated with the SDK. -->

# Templates — operations

Accessor: `client.templates` · Source: `ahasend/apis/templates.py` · 11 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.templates.create_template

- **Route**: `POST /v2/accounts/{account_id}/templates`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def create_template(account_id: UUID, body: CreateTemplateRequest | CreateTemplateRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `body`
- **Params**: `account_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `Template`
- **Returns (raw)**: `ApiResult[Template, CreateTemplateErrorBody]`
- **Error**: `CreateTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 409, 422, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateTemplateRequest` | `ahasend/models/create_template_request.py` |
| `CreateTemplateRequestDict` | `ahasend/models/create_template_request.py` |
| `Template` | `ahasend/models/template.py` |
| `CreateTemplateErrorBody` | `ahasend/errors/create_template_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.templates.delete_template

- **Route**: `DELETE /v2/accounts/{account_id}/templates/{template_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def delete_template(account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `template_id`
- **Params**: `account_id` — path · `template_id` — path
- **Returns (parsed)**: `SuccessResponse`
- **Returns (raw)**: `ApiResult[SuccessResponse, DeleteTemplateErrorBody]`
- **Error**: `DeleteTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuccessResponse` | `ahasend/models/success_response.py` |
| `DeleteTemplateErrorBody` | `ahasend/errors/delete_template_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.templates.discard_template_draft

- **Route**: `DELETE /v2/accounts/{account_id}/templates/{template_id}/draft`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def discard_template_draft(account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `template_id`
- **Params**: `account_id` — path · `template_id` — path
- **Returns (parsed)**: `Template`
- **Returns (raw)**: `ApiResult[Template, DiscardTemplateDraftErrorBody]`
- **Error**: `DiscardTemplateDraftErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Template` | `ahasend/models/template.py` |
| `DiscardTemplateDraftErrorBody` | `ahasend/errors/discard_template_draft_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.templates.get_template

- **Route**: `GET /v2/accounts/{account_id}/templates/{template_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_template(account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `template_id`
- **Params**: `account_id` — path · `template_id` — path
- **Returns (parsed)**: `Template`
- **Returns (raw)**: `ApiResult[Template, GetTemplateErrorBody]`
- **Error**: `GetTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Template` | `ahasend/models/template.py` |
| `GetTemplateErrorBody` | `ahasend/errors/get_template_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.templates.get_template_draft

- **Route**: `GET /v2/accounts/{account_id}/templates/{template_id}/draft`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_template_draft(account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `template_id`
- **Params**: `account_id` — path · `template_id` — path
- **Returns (parsed)**: `TemplateDraft`
- **Returns (raw)**: `ApiResult[TemplateDraft, GetTemplateDraftErrorBody]`
- **Error**: `GetTemplateDraftErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TemplateDraft` | `ahasend/models/template_draft.py` |
| `GetTemplateDraftErrorBody` | `ahasend/errors/get_template_draft_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.templates.get_template_version

- **Route**: `GET /v2/accounts/{account_id}/templates/{template_id}/versions/{version_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_template_version(account_id: UUID, template_id: UUID, version_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `template_id`, `version_id`
- **Params**: `account_id` — path · `template_id` — path · `version_id` — path
- **Returns (parsed)**: `TemplateVersionDetail`
- **Returns (raw)**: `ApiResult[TemplateVersionDetail, GetTemplateVersionErrorBody]`
- **Error**: `GetTemplateVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TemplateVersionDetail` | `ahasend/models/template_version_detail.py` |
| `GetTemplateVersionErrorBody` | `ahasend/errors/get_template_version_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.templates.list_template_versions

- **Route**: `GET /v2/accounts/{account_id}/templates/{template_id}/versions`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def list_template_versions(account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `template_id`
- **Params**: `account_id` — path · `template_id` — path
- **Returns (parsed)**: `TemplateVersionsResponse`
- **Returns (raw)**: `ApiResult[TemplateVersionsResponse, ListTemplateVersionsErrorBody]`
- **Error**: `ListTemplateVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TemplateVersionsResponse` | `ahasend/models/template_versions_response.py` |
| `ListTemplateVersionsErrorBody` | `ahasend/errors/list_template_versions_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.templates.list_templates

- **Route**: `GET /v2/accounts/{account_id}/templates`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def list_templates(account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path · `limit` — query · `after` — query · `before` — query
- **Returns (parsed)**: `PaginatedTemplatesResponse`
- **Returns (raw)**: `ApiResult[PaginatedTemplatesResponse, ListTemplatesErrorBody]`
- **Error**: `ListTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaginatedTemplatesResponse` | `ahasend/models/paginated_templates_response.py` |
| `ListTemplatesErrorBody` | `ahasend/errors/list_templates_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.templates.publish_template

- **Route**: `POST /v2/accounts/{account_id}/templates/{template_id}/publish`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def publish_template(account_id: UUID, template_id: UUID, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `template_id`
- **Params**: `account_id` — path · `template_id` — path · `idempotency_key` — header `Idempotency-Key`
- **Returns (parsed)**: `Template`
- **Returns (raw)**: `ApiResult[Template, PublishTemplateErrorBody]`
- **Error**: `PublishTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 422, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Template` | `ahasend/models/template.py` |
| `PublishTemplateErrorBody` | `ahasend/errors/publish_template_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.templates.restore_template_version

- **Route**: `POST /v2/accounts/{account_id}/templates/{template_id}/versions/{version_id}/restore`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def restore_template_version(account_id: UUID, template_id: UUID, version_id: UUID, *, idempotency_key: str | None = None, body: RestoreTemplateVersionRequest | RestoreTemplateVersionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `template_id`, `version_id`
- **Params**: `account_id` — path · `template_id` — path · `version_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `Template`
- **Returns (raw)**: `ApiResult[Template, RestoreTemplateVersionErrorBody]`
- **Error**: `RestoreTemplateVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 422, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestoreTemplateVersionRequest` | `ahasend/models/restore_template_version_request.py` |
| `RestoreTemplateVersionRequestDict` | `ahasend/models/restore_template_version_request.py` |
| `Template` | `ahasend/models/template.py` |
| `RestoreTemplateVersionErrorBody` | `ahasend/errors/restore_template_version_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.templates.update_template

- **Route**: `PUT /v2/accounts/{account_id}/templates/{template_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def update_template(account_id: UUID, template_id: UUID, body: UpdateTemplateRequest | UpdateTemplateRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `template_id`, `body`
- **Params**: `account_id` — path · `template_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `Template`
- **Returns (raw)**: `ApiResult[Template, UpdateTemplateErrorBody]`
- **Error**: `UpdateTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 422, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateTemplateRequest` | `ahasend/models/update_template_request.py` |
| `UpdateTemplateRequestDict` | `ahasend/models/update_template_request.py` |
| `Template` | `ahasend/models/template.py` |
| `UpdateTemplateErrorBody` | `ahasend/errors/update_template_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

