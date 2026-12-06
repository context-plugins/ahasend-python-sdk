<!-- Generated file — do not edit; regenerated with the SDK. -->

# Contacts — operations

Accessor: `client.contacts` · Source: `ahasend/apis/contacts.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.contacts.batch_upsert_contacts

- **Route**: `POST /v2/accounts/{account_id}/contacts/batch`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def batch_upsert_contacts(account_id: UUID, body: BatchUpsertContactsRequest | BatchUpsertContactsRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `body`
- **Params**: `account_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `BatchUpsertContactsResponse`
- **Returns (raw)**: `ApiResult[BatchUpsertContactsResponse, BatchUpsertContactsErrorBody]`
- **Error**: `BatchUpsertContactsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 409, 422, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchUpsertContactsRequest` | `ahasend/models/batch_upsert_contacts_request.py` |
| `BatchUpsertContactsRequestDict` | `ahasend/models/batch_upsert_contacts_request.py` |
| `BatchUpsertContactsResponse` | `ahasend/models/batch_upsert_contacts_response.py` |
| `BatchUpsertContactsErrorBody` | `ahasend/errors/batch_upsert_contacts_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.contacts.create_contact

- **Route**: `POST /v2/accounts/{account_id}/contacts`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def create_contact(account_id: UUID, body: CreateContactRequest | CreateContactRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `body`
- **Params**: `account_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `Contact`
- **Returns (raw)**: `ApiResult[Contact, CreateContactErrorBody]`
- **Error**: `CreateContactErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 409, 422, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateContactRequest` | `ahasend/models/create_contact_request.py` |
| `CreateContactRequestDict` | `ahasend/models/create_contact_request.py` |
| `Contact` | `ahasend/models/contact.py` |
| `CreateContactErrorBody` | `ahasend/errors/create_contact_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.contacts.delete_contact

- **Route**: `DELETE /v2/accounts/{account_id}/contacts/{id_or_email}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def delete_contact(account_id: UUID, id_or_email: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `id_or_email`
- **Params**: `account_id` — path · `id_or_email` — path
- **Returns (parsed)**: `SuccessResponse`
- **Returns (raw)**: `ApiResult[SuccessResponse, DeleteContactErrorBody]`
- **Error**: `DeleteContactErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuccessResponse` | `ahasend/models/success_response.py` |
| `DeleteContactErrorBody` | `ahasend/errors/delete_contact_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.contacts.get_contact

- **Route**: `GET /v2/accounts/{account_id}/contacts/{id_or_email}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_contact(account_id: UUID, id_or_email: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `id_or_email`
- **Params**: `account_id` — path · `id_or_email` — path
- **Returns (parsed)**: `Contact`
- **Returns (raw)**: `ApiResult[Contact, GetContactErrorBody]`
- **Error**: `GetContactErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Contact` | `ahasend/models/contact.py` |
| `GetContactErrorBody` | `ahasend/errors/get_contact_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.contacts.get_contacts

- **Route**: `GET /v2/accounts/{account_id}/contacts`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_contacts(account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, email: EmailStr | None = None, status: StatusOrStr | None = None, subscribed: bool | None = None, from_time: RFC3339DateTime | None = None, to_time: RFC3339DateTime | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path · `limit` — query · `after` — query · `before` — query · `email` — query · `status` — query · `subscribed` — query · `from_time` — query · `to_time` — query
- **Returns (parsed)**: `PaginatedContactsResponse`
- **Returns (raw)**: `ApiResult[PaginatedContactsResponse, GetContactsErrorBody]`
- **Error**: `GetContactsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusOrStr` | `ahasend/models/enums/status.py` |
| `PaginatedContactsResponse` | `ahasend/models/paginated_contacts_response.py` |
| `GetContactsErrorBody` | `ahasend/errors/get_contacts_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.contacts.update_contact

- **Route**: `PUT /v2/accounts/{account_id}/contacts/{id_or_email}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def update_contact(account_id: UUID, id_or_email: str, body: UpdateContactRequest | UpdateContactRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `id_or_email`, `body`
- **Params**: `account_id` — path · `id_or_email` — path · `body` — JSON body
- **Returns (parsed)**: `Contact`
- **Returns (raw)**: `ApiResult[Contact, UpdateContactErrorBody]`
- **Error**: `UpdateContactErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateContactRequest` | `ahasend/models/update_contact_request.py` |
| `UpdateContactRequestDict` | `ahasend/models/update_contact_request.py` |
| `Contact` | `ahasend/models/contact.py` |
| `UpdateContactErrorBody` | `ahasend/errors/update_contact_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

