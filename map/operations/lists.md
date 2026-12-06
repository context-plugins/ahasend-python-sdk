<!-- Generated file — do not edit; regenerated with the SDK. -->

# Lists — operations

Accessor: `client.lists` · Source: `ahasend/apis/lists.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.lists.batch_add_list_contacts

- **Route**: `POST /v2/accounts/{account_id}/lists/{list_id}/contacts/batch`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def batch_add_list_contacts(account_id: UUID, list_id: UUID, body: BatchAddListContactsRequest | BatchAddListContactsRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `list_id`, `body`
- **Params**: `account_id` — path · `list_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `BatchAddListContactsResponse`
- **Returns (raw)**: `ApiResult[BatchAddListContactsResponse, BatchAddListContactsErrorBody]`
- **Error**: `BatchAddListContactsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 422, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchAddListContactsRequest` | `ahasend/models/batch_add_list_contacts_request.py` |
| `BatchAddListContactsRequestDict` | `ahasend/models/batch_add_list_contacts_request.py` |
| `BatchAddListContactsResponse` | `ahasend/models/batch_add_list_contacts_response.py` |
| `BatchAddListContactsErrorBody` | `ahasend/errors/batch_add_list_contacts_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.lists.create_list

- **Route**: `POST /v2/accounts/{account_id}/lists`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def create_list(account_id: UUID, body: CreateContactListRequest | CreateContactListRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `body`
- **Params**: `account_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `ContactList`
- **Returns (raw)**: `ApiResult[ContactList, CreateListErrorBody]`
- **Error**: `CreateListErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 409, 422, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateContactListRequest` | `ahasend/models/create_contact_list_request.py` |
| `CreateContactListRequestDict` | `ahasend/models/create_contact_list_request.py` |
| `ContactList` | `ahasend/models/contact_list.py` |
| `CreateListErrorBody` | `ahasend/errors/create_list_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.lists.delete_list

- **Route**: `DELETE /v2/accounts/{account_id}/lists/{list_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def delete_list(account_id: UUID, list_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `list_id`
- **Params**: `account_id` — path · `list_id` — path
- **Returns (parsed)**: `SuccessResponse`
- **Returns (raw)**: `ApiResult[SuccessResponse, DeleteListErrorBody]`
- **Error**: `DeleteListErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuccessResponse` | `ahasend/models/success_response.py` |
| `DeleteListErrorBody` | `ahasend/errors/delete_list_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.lists.delete_list_contact

- **Route**: `DELETE /v2/accounts/{account_id}/lists/{list_id}/contacts/{id_or_email}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def delete_list_contact(account_id: UUID, list_id: UUID, id_or_email: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `list_id`, `id_or_email`
- **Params**: `account_id` — path · `list_id` — path · `id_or_email` — path
- **Returns (parsed)**: `SuccessResponse`
- **Returns (raw)**: `ApiResult[SuccessResponse, DeleteListContactErrorBody]`
- **Error**: `DeleteListContactErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuccessResponse` | `ahasend/models/success_response.py` |
| `DeleteListContactErrorBody` | `ahasend/errors/delete_list_contact_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.lists.get_contact_lists

- **Route**: `GET /v2/accounts/{account_id}/contacts/{id_or_email}/lists`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_contact_lists(account_id: UUID, id_or_email: str, *, limit: int | None = 100, after: str | None = None, before: str | None = None, subscription_status: SubscriptionStatusVariantIvzoybOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `id_or_email`
- **Params**: `account_id` — path · `id_or_email` — path · `limit` — query · `after` — query · `before` — query · `subscription_status` — query
- **Returns (parsed)**: `PaginatedListContactsResponse`
- **Returns (raw)**: `ApiResult[PaginatedListContactsResponse, GetContactListsErrorBody]`
- **Error**: `GetContactListsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscriptionStatusVariantIvzoybOrStr` | `ahasend/models/enums/subscription_status_variant_ivzoyb.py` |
| `PaginatedListContactsResponse` | `ahasend/models/paginated_list_contacts_response.py` |
| `GetContactListsErrorBody` | `ahasend/errors/get_contact_lists_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.lists.get_list

- **Route**: `GET /v2/accounts/{account_id}/lists/{list_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_list(account_id: UUID, list_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `list_id`
- **Params**: `account_id` — path · `list_id` — path
- **Returns (parsed)**: `ContactList`
- **Returns (raw)**: `ApiResult[ContactList, GetListErrorBody]`
- **Error**: `GetListErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactList` | `ahasend/models/contact_list.py` |
| `GetListErrorBody` | `ahasend/errors/get_list_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.lists.get_list_contacts

- **Route**: `GET /v2/accounts/{account_id}/lists/{list_id}/contacts`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_list_contacts(account_id: UUID, list_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, subscription_status: SubscriptionStatusVariantIvzoybOrStr | None = None, email: EmailStr | None = None, include_contacts: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `list_id`
- **Params**: `account_id` — path · `list_id` — path · `limit` — query · `after` — query · `before` — query · `subscription_status` — query · `email` — query · `include_contacts` — query
- **Returns (parsed)**: `PaginatedListContactsResponse`
- **Returns (raw)**: `ApiResult[PaginatedListContactsResponse, GetListContactsErrorBody]`
- **Error**: `GetListContactsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscriptionStatusVariantIvzoybOrStr` | `ahasend/models/enums/subscription_status_variant_ivzoyb.py` |
| `PaginatedListContactsResponse` | `ahasend/models/paginated_list_contacts_response.py` |
| `GetListContactsErrorBody` | `ahasend/errors/get_list_contacts_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.lists.get_lists

- **Route**: `GET /v2/accounts/{account_id}/lists`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_lists(account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path · `limit` — query · `after` — query · `before` — query · `name` — query
- **Returns (parsed)**: `PaginatedContactListsResponse`
- **Returns (raw)**: `ApiResult[PaginatedContactListsResponse, GetListsErrorBody]`
- **Error**: `GetListsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaginatedContactListsResponse` | `ahasend/models/paginated_contact_lists_response.py` |
| `GetListsErrorBody` | `ahasend/errors/get_lists_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.lists.update_list

- **Route**: `PUT /v2/accounts/{account_id}/lists/{list_id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def update_list(account_id: UUID, list_id: UUID, body: UpdateContactListRequest | UpdateContactListRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `list_id`, `body`
- **Params**: `account_id` — path · `list_id` — path · `body` — JSON body
- **Returns (parsed)**: `ContactList`
- **Returns (raw)**: `ApiResult[ContactList, UpdateListErrorBody]`
- **Error**: `UpdateListErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateContactListRequest` | `ahasend/models/update_contact_list_request.py` |
| `UpdateContactListRequestDict` | `ahasend/models/update_contact_list_request.py` |
| `ContactList` | `ahasend/models/contact_list.py` |
| `UpdateListErrorBody` | `ahasend/errors/update_list_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.lists.upsert_list_contact

- **Route**: `PUT /v2/accounts/{account_id}/lists/{list_id}/contacts/{id_or_email}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def upsert_list_contact(account_id: UUID, list_id: UUID, id_or_email: str, body: UpsertListContactRequest | UpsertListContactRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `list_id`, `id_or_email`, `body`
- **Params**: `account_id` — path · `list_id` — path · `id_or_email` — path · `body` — JSON body
- **Returns (parsed)**: `ListContact`
- **Returns (raw)**: `ApiResult[ListContact, UpsertListContactErrorBody]`
- **Error**: `UpsertListContactErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpsertListContactRequest` | `ahasend/models/upsert_list_contact_request.py` |
| `UpsertListContactRequestDict` | `ahasend/models/upsert_list_contact_request.py` |
| `ListContact` | `ahasend/models/list_contact.py` |
| `UpsertListContactErrorBody` | `ahasend/errors/upsert_list_contact_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

