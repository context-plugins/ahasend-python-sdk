<!-- Generated file — do not edit; regenerated with the SDK. -->

# Messages — operations

Accessor: `client.messages` · Source: `ahasend/apis/messages.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.messages.cancel_message

- **Route**: `DELETE /v2/accounts/{account_id}/messages/{message_id}/cancel`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def cancel_message(account_id: UUID, message_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `message_id`
- **Params**: `account_id` — path · `message_id` — path
- **Returns (parsed)**: `SuccessResponse`
- **Returns (raw)**: `ApiResult[SuccessResponse, CancelMessageErrorBody]`
- **Error**: `CancelMessageErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuccessResponse` | `ahasend/models/success_response.py` |
| `CancelMessageErrorBody` | `ahasend/errors/cancel_message_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.messages.create_conversation_message

- **Route**: `POST /v2/accounts/{account_id}/messages/conversation`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def create_conversation_message(account_id: UUID, body: CreateConversationMessageRequest | CreateConversationMessageRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `body`
- **Params**: `account_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `CreateMessageResponse`
- **Returns (raw)**: `ApiResult[CreateMessageResponse, CreateConversationMessageErrorBody]`
- **Error**: `CreateConversationMessageErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 409, 422, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateConversationMessageRequest` | `ahasend/models/create_conversation_message_request.py` |
| `CreateConversationMessageRequestDict` | `ahasend/models/create_conversation_message_request.py` |
| `CreateMessageResponse` | `ahasend/models/create_message_response.py` |
| `CreateConversationMessageErrorBody` | `ahasend/errors/create_conversation_message_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.messages.create_message

- **Route**: `POST /v2/accounts/{account_id}/messages`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def create_message(account_id: UUID, body: CreateMessageRequest | CreateMessageRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `body`
- **Params**: `account_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `CreateMessageResponse`
- **Returns (raw)**: `ApiResult[CreateMessageResponse, CreateMessageErrorBody]`
- **Error**: `CreateMessageErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 409, 422, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateMessageRequest` | `ahasend/models/create_message_request.py` |
| `CreateMessageRequestDict` | `ahasend/models/create_message_request.py` |
| `CreateMessageResponse` | `ahasend/models/create_message_response.py` |
| `CreateMessageErrorBody` | `ahasend/errors/create_message_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.messages.create_template_message

- **Route**: `POST /v2/accounts/{account_id}/messages/template`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def create_template_message(account_id: UUID, body: CreateTemplateMessageRequest | CreateTemplateMessageRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `body`
- **Params**: `account_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `CreateMessageResponse`
- **Returns (raw)**: `ApiResult[CreateMessageResponse, CreateTemplateMessageErrorBody]`
- **Error**: `CreateTemplateMessageErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 422, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateTemplateMessageRequest` | `ahasend/models/create_template_message_request.py` |
| `CreateTemplateMessageRequestDict` | `ahasend/models/create_template_message_request.py` |
| `CreateMessageResponse` | `ahasend/models/create_message_response.py` |
| `CreateTemplateMessageErrorBody` | `ahasend/errors/create_template_message_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.messages.get_message

- **Route**: `GET /v2/accounts/{account_id}/messages/{message_id}`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_message(account_id: UUID, message_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `message_id`
- **Params**: `account_id` — path · `message_id` — path
- **Returns (parsed)**: `Message`
- **Returns (raw)**: `ApiResult[Message, GetMessageErrorBody]`
- **Error**: `GetMessageErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Message` | `ahasend/models/message.py` |
| `GetMessageErrorBody` | `ahasend/errors/get_message_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.messages.get_messages

- **Route**: `GET /v2/accounts/{account_id}/messages`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_messages(account_id: UUID, *, status: str | None = None, sender: EmailStr | None = None, recipient: EmailStr | None = None, subject: str | None = None, message_id_header: str | None = None, tags: str | None = None, from_time: RFC3339DateTime | None = None, to_time: RFC3339DateTime | None = None, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path · `status` — query · `sender` — query · `recipient` — query · `subject` — query · `message_id_header` — query · `tags` — query · `from_time` — query · `to_time` — query · `limit` — query · `after` — query · `before` — query
- **Returns (parsed)**: `PaginatedMessagesResponse`
- **Returns (raw)**: `ApiResult[PaginatedMessagesResponse, GetMessagesErrorBody]`
- **Error**: `GetMessagesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaginatedMessagesResponse` | `ahasend/models/paginated_messages_response.py` |
| `GetMessagesErrorBody` | `ahasend/errors/get_messages_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

