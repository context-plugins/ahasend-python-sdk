# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AhasendClient](ahasend/client.py)

## ApiKeys

> Source: [ApiKeys](ahasend/apis/api_keys.py)

<details>
<summary><code>def create_api_key(account_id: UUID, body: CreateApiKeyRequest | CreateApiKeyRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[V2AccountsApiKeysResponse, CreateApiKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new API key with the specified scopes

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.api_keys.with_raw_response.create_api_key(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateApiKeyRequest(label="some example string", scopes=["some example string"]),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V2AccountsApiKeysResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateApiKeyErrorBody
```

**Async**

```python
result = await async_client.api_keys.with_raw_response.create_api_key(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateApiKeyRequest(label="some example string", scopes=["some example string"]),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V2AccountsApiKeysResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateApiKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>body</code> | <code>[CreateApiKeyRequest](ahasend/models/create_api_key_request.py) \| [CreateApiKeyRequestDict](ahasend/models/create_api_key_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[V2AccountsApiKeysResponse](ahasend/models/v2_accounts_api_keys_response.py), [CreateApiKeyErrorBody](ahasend/errors/create_api_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[V2AccountsApiKeysResponse](ahasend/models/v2_accounts_api_keys_response.py)</code> -- API key created successfully

**On `Failure`**: `error` is <code>[CreateApiKeyErrorBody](ahasend/errors/create_api_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 422, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_api_key(account_id: UUID, key_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessResponse, DeleteApiKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an API key

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.api_keys.with_raw_response.delete_api_key(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApiKeyErrorBody
```

**Async**

```python
result = await async_client.api_keys.with_raw_response.delete_api_key(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApiKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>key_id</code> | <code>UUID</code> | API Key ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SuccessResponse](ahasend/models/success_response.py), [DeleteApiKeyErrorBody](ahasend/errors/delete_api_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- API key deleted successfully

**On `Failure`**: `error` is <code>[DeleteApiKeyErrorBody](ahasend/errors/delete_api_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_key(account_id: UUID, key_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiKey, GetApiKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a specific API key by ID

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.api_keys.with_raw_response.get_api_key(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiKey
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiKeyErrorBody
```

**Async**

```python
result = await async_client.api_keys.with_raw_response.get_api_key(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiKey
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>key_id</code> | <code>UUID</code> | API Key ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[ApiKey](ahasend/models/api_key.py), [GetApiKeyErrorBody](ahasend/errors/get_api_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiKey](ahasend/models/api_key.py)</code> -- API key details

**On `Failure`**: `error` is <code>[GetApiKeyErrorBody](ahasend/errors/get_api_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_keys(account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PaginatedApiKeysResponse, GetApiKeysErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of API keys for the account

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.api_keys.with_raw_response.get_api_keys(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedApiKeysResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiKeysErrorBody
```

**Async**

```python
result = await async_client.api_keys.with_raw_response.get_api_keys(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedApiKeysResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiKeysErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return<br>**Default**: <code>100</code> |
| <code>after</code> | <code>str \| None</code> | Pagination cursor for the next page. Provide the value provided in `next_cursor` from the response.<br>**Default**: <code>None</code> |
| <code>before</code> | <code>str \| None</code> | Pagination cursor for the previous page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[PaginatedApiKeysResponse](ahasend/models/paginated_api_keys_response.py), [GetApiKeysErrorBody](ahasend/errors/get_api_keys_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PaginatedApiKeysResponse](ahasend/models/paginated_api_keys_response.py)</code> -- List of API keys

**On `Failure`**: `error` is <code>[GetApiKeysErrorBody](ahasend/errors/get_api_keys_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_api_key(account_id: UUID, key_id: UUID, body: UpdateApiKeyRequestUpdateApiKeyAnyOf | UpdateApiKeyRequestUpdateApiKeyAnyOfDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiKey, UpdateApiKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing API key's label and scopes

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.api_keys.with_raw_response.update_api_key(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UpdateApiKeyRequest(label="some example string"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiKey
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateApiKeyErrorBody
```

**Async**

```python
result = await async_client.api_keys.with_raw_response.update_api_key(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UpdateApiKeyRequest(label="some example string"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiKey
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateApiKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>key_id</code> | <code>UUID</code> | API Key ID |
| <code>body</code> | <code>[UpdateApiKeyRequestUpdateApiKeyAnyOf](ahasend/models/unions/update_api_key_request_update_api_key_any_of.py) \| [UpdateApiKeyRequestUpdateApiKeyAnyOfDict](ahasend/models/unions/update_api_key_request_update_api_key_any_of.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[ApiKey](ahasend/models/api_key.py), [UpdateApiKeyErrorBody](ahasend/errors/update_api_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiKey](ahasend/models/api_key.py)</code> -- API key updated successfully

**On `Failure`**: `error` is <code>[UpdateApiKeyErrorBody](ahasend/errors/update_api_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Accounts

> Source: [Accounts](ahasend/apis/accounts.py)

<details>
<summary><code>def add_account_member(account_id: UUID, body: AddMemberRequest | AddMemberRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UserAccount, AddAccountMemberErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a new member to the account

**Validation Requirements:**
- `email` must be a valid email address
- `role` must be one of: Administrator, Developer, Analyst, Billing Manager

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.accounts.with_raw_response.add_account_member(
    UUID("00000000-0000-0000-0000-000000000000"),
    AddMemberRequest(email="user@example.com", role=RoleAddMemberRequest.ADMINISTRATOR),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UserAccount
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddAccountMemberErrorBody
```

**Async**

```python
result = await async_client.accounts.with_raw_response.add_account_member(
    UUID("00000000-0000-0000-0000-000000000000"),
    AddMemberRequest(email="user@example.com", role=RoleAddMemberRequest.ADMINISTRATOR),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UserAccount
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddAccountMemberErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>body</code> | <code>[AddMemberRequest](ahasend/models/add_member_request.py) \| [AddMemberRequestDict](ahasend/models/add_member_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[UserAccount](ahasend/models/user_account.py), [AddAccountMemberErrorBody](ahasend/errors/add_account_member_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UserAccount](ahasend/models/user_account.py)</code> -- Member added successfully

**On `Failure`**: `error` is <code>[AddAccountMemberErrorBody](ahasend/errors/add_account_member_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 422, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_account(account_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Account, GetAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns account information

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.accounts.with_raw_response.get_account(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Account
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountErrorBody
```

**Async**

```python
result = await async_client.accounts.with_raw_response.get_account(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Account
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Account](ahasend/models/account.py), [GetAccountErrorBody](ahasend/errors/get_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Account](ahasend/models/account.py)</code> -- Account details

**On `Failure`**: `error` is <code>[GetAccountErrorBody](ahasend/errors/get_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_account_members(account_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AccountMembersResponse, GetAccountMembersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of account members

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.accounts.with_raw_response.get_account_members(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AccountMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountMembersErrorBody
```

**Async**

```python
result = await async_client.accounts.with_raw_response.get_account_members(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AccountMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[AccountMembersResponse](ahasend/models/account_members_response.py), [GetAccountMembersErrorBody](ahasend/errors/get_account_members_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AccountMembersResponse](ahasend/models/account_members_response.py)</code> -- List of account members

**On `Failure`**: `error` is <code>[GetAccountMembersErrorBody](ahasend/errors/get_account_members_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_account_member(account_id: UUID, user_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessResponse, RemoveAccountMemberErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a member from the account

**Restrictions:**
- You cannot delete yourself
- You cannot delete the account owner

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.accounts.with_raw_response.remove_account_member(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveAccountMemberErrorBody
```

**Async**

```python
result = await async_client.accounts.with_raw_response.remove_account_member(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveAccountMemberErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>user_id</code> | <code>UUID</code> | User ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SuccessResponse](ahasend/models/success_response.py), [RemoveAccountMemberErrorBody](ahasend/errors/remove_account_member_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Member removed successfully

**On `Failure`**: `error` is <code>[RemoveAccountMemberErrorBody](ahasend/errors/remove_account_member_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_account(account_id: UUID, body: UpdateAccountRequest | UpdateAccountRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Account, UpdateAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates account settings

**Validation Requirements:**
- `name` must be maximum 255 characters
- `website` must be a domain such as `acme.com`, or an http(s) URL such as `https://acme.com`; it is stored as the host, so `https://acme.com/team` is read back as `acme.com`. Maximum 255 characters
- `message_metadata_retention` must be between 1 and 30 days
- `message_data_retention` must be between 0 and 30 days

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.accounts.with_raw_response.update_account(
    UUID("00000000-0000-0000-0000-000000000000"), UpdateAccountRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Account
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAccountErrorBody
```

**Async**

```python
result = await async_client.accounts.with_raw_response.update_account(
    UUID("00000000-0000-0000-0000-000000000000"), UpdateAccountRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Account
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>body</code> | <code>[UpdateAccountRequest](ahasend/models/update_account_request.py) \| [UpdateAccountRequestDict](ahasend/models/update_account_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Account](ahasend/models/account.py), [UpdateAccountErrorBody](ahasend/errors/update_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Account](ahasend/models/account.py)</code> -- Account updated successfully

**On `Failure`**: `error` is <code>[UpdateAccountErrorBody](ahasend/errors/update_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CampaignTemplates

> Source: [CampaignTemplates](ahasend/apis/campaign_templates.py)

<details>
<summary><code>def create_campaign_template(account_id: UUID, body: CreateCampaignTemplateRequest | CreateCampaignTemplateRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CampaignTemplate, CreateCampaignTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a campaign template. A campaign template has no draft: what
the request sets is what a campaign made from the template copies.

`content.mjml` makes an `advanced` campaign template and
`content.html` an `html` one. A campaign template with neither must
name its `editor`; without `content` it is created with an empty
design, which the dashboard's editor opens. The editor never changes
after create.

MJML is compiled in strict mode, and HTML must use full `https://`
URLs for its images and stylesheets: the API cannot upload files.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.campaign_templates.with_raw_response.create_campaign_template(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateCampaignTemplateRequest(name="some example string"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CampaignTemplate
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCampaignTemplateErrorBody
```

**Async**

```python
result = await async_client.campaign_templates.with_raw_response.create_campaign_template(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateCampaignTemplateRequest(name="some example string"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CampaignTemplate
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCampaignTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>body</code> | <code>[CreateCampaignTemplateRequest](ahasend/models/create_campaign_template_request.py) \| [CreateCampaignTemplateRequestDict](ahasend/models/create_campaign_template_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[CampaignTemplate](ahasend/models/campaign_template.py), [CreateCampaignTemplateErrorBody](ahasend/errors/create_campaign_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CampaignTemplate](ahasend/models/campaign_template.py)</code> -- Campaign template created

**On `Failure`**: `error` is <code>[CreateCampaignTemplateErrorBody](ahasend/errors/create_campaign_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 422, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_campaign_template(account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessResponse, DeleteCampaignTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a campaign template, as the dashboard does. Campaigns made
from it keep their own copies, and a second delete answers 404.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.campaign_templates.with_raw_response.delete_campaign_template(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCampaignTemplateErrorBody
```

**Async**

```python
result = await async_client.campaign_templates.with_raw_response.delete_campaign_template(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCampaignTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>template_id</code> | <code>UUID</code> | Campaign template ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SuccessResponse](ahasend/models/success_response.py), [DeleteCampaignTemplateErrorBody](ahasend/errors/delete_campaign_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Campaign template deleted

**On `Failure`**: `error` is <code>[DeleteCampaignTemplateErrorBody](ahasend/errors/delete_campaign_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_campaign_template(account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CampaignTemplate, GetCampaignTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns one of the account's campaign templates with its content. A
transactional template's ID is not addressable here and answers 404.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.campaign_templates.with_raw_response.get_campaign_template(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CampaignTemplate
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCampaignTemplateErrorBody
```

**Async**

```python
result = await async_client.campaign_templates.with_raw_response.get_campaign_template(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CampaignTemplate
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCampaignTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>template_id</code> | <code>UUID</code> | Campaign template ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[CampaignTemplate](ahasend/models/campaign_template.py), [GetCampaignTemplateErrorBody](ahasend/errors/get_campaign_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CampaignTemplate](ahasend/models/campaign_template.py)</code> -- Campaign template

**On `Failure`**: `error` is <code>[GetCampaignTemplateErrorBody](ahasend/errors/get_campaign_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_campaign_templates(account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PaginatedCampaignTemplatesResponse, ListCampaignTemplatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a cursor-paginated list of the account's campaign templates,
newest first. Transactional templates are a different resource and
never appear here. Each campaign template is listed without its
`content`; Get Campaign Template returns it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.campaign_templates.with_raw_response.list_campaign_templates(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedCampaignTemplatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCampaignTemplatesErrorBody
```

**Async**

```python
result = await async_client.campaign_templates.with_raw_response.list_campaign_templates(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedCampaignTemplatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCampaignTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return (1-100)<br>**Default**: <code>100</code> |
| <code>after</code> | <code>str \| None</code> | Pagination cursor for the next page. Provide the value from `next_cursor` in the response.<br>**Default**: <code>None</code> |
| <code>before</code> | <code>str \| None</code> | Pagination cursor for the previous page. Provide the value from `previous_cursor` in the response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[PaginatedCampaignTemplatesResponse](ahasend/models/paginated_campaign_templates_response.py), [ListCampaignTemplatesErrorBody](ahasend/errors/list_campaign_templates_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PaginatedCampaignTemplatesResponse](ahasend/models/paginated_campaign_templates_response.py)</code> -- Paginated campaign templates

**On `Failure`**: `error` is <code>[ListCampaignTemplatesErrorBody](ahasend/errors/list_campaign_templates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_campaign_template(account_id: UUID, template_id: UUID, body: UpdateCampaignTemplateRequest | UpdateCampaignTemplateRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CampaignTemplate, UpdateCampaignTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes a campaign template's name, its content, or both. A field the
request leaves out is neither changed nor checked. The change applies
at once; campaigns already made from the template keep their own
copies. A name or content equal to the stored one changes nothing, so
the same request can be repeated safely. The editor never changes.

The design of a `simple` campaign template can be changed only in the
dashboard: send only `content.text` for one. A design saved later in
the dashboard, also from an editor opened before this request,
replaces the design this request wrote.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.campaign_templates.with_raw_response.update_campaign_template(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UpdateCampaignTemplateRequest(),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CampaignTemplate
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCampaignTemplateErrorBody
```

**Async**

```python
result = await async_client.campaign_templates.with_raw_response.update_campaign_template(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UpdateCampaignTemplateRequest(),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CampaignTemplate
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCampaignTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>template_id</code> | <code>UUID</code> | Campaign template ID |
| <code>body</code> | <code>[UpdateCampaignTemplateRequest](ahasend/models/update_campaign_template_request.py) \| [UpdateCampaignTemplateRequestDict](ahasend/models/update_campaign_template_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[CampaignTemplate](ahasend/models/campaign_template.py), [UpdateCampaignTemplateErrorBody](ahasend/errors/update_campaign_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CampaignTemplate](ahasend/models/campaign_template.py)</code> -- Campaign template updated

**On `Failure`**: `error` is <code>[UpdateCampaignTemplateErrorBody](ahasend/errors/update_campaign_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 422, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Campaigns

> Source: [Campaigns](ahasend/apis/campaigns.py)

<details>
<summary><code>def create_campaign(account_id: UUID, body: CreateCampaignRequest | CreateCampaignRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Campaign, CreateCampaignErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a draft marketing campaign. Every field but `name` is
optional and can be set later with Update Campaign; the campaign
answers its `issues` until it is ready to send.

The design comes from `content` (`content.mjml` makes an `advanced`
design and `content.html` an `html` one), from an `editor` alone (an
empty design the dashboard's editor opens), or from a campaign
template named by `template_id`, which the campaign copies. MJML is
compiled in strict mode, and HTML must use full `https://` URLs for
its images and stylesheets: the API cannot upload files.

The subject, preview text, sender and reply-to are checked by the
rules of the dashboard, and their refusals use the dashboard's
sentences.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.campaigns.with_raw_response.create_campaign(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateCampaignRequest(name="some example string"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Campaign
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCampaignErrorBody
```

**Async**

```python
result = await async_client.campaigns.with_raw_response.create_campaign(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateCampaignRequest(name="some example string"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Campaign
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCampaignErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>body</code> | <code>[CreateCampaignRequest](ahasend/models/create_campaign_request.py) \| [CreateCampaignRequestDict](ahasend/models/create_campaign_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Campaign](ahasend/models/campaign.py), [CreateCampaignErrorBody](ahasend/errors/create_campaign_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Campaign](ahasend/models/campaign.py)</code> -- Campaign created

**On `Failure`**: `error` is <code>[CreateCampaignErrorBody](ahasend/errors/create_campaign_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 422, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_campaign(account_id: UUID, campaign_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessResponse, DeleteCampaignErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a draft campaign with its design and its list choices. A
campaign that is not a draft cannot be deleted, and a second delete
answers 404.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.campaigns.with_raw_response.delete_campaign(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCampaignErrorBody
```

**Async**

```python
result = await async_client.campaigns.with_raw_response.delete_campaign(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCampaignErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>campaign_id</code> | <code>UUID</code> | Campaign ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SuccessResponse](ahasend/models/success_response.py), [DeleteCampaignErrorBody](ahasend/errors/delete_campaign_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Campaign deleted

**On `Failure`**: `error` is <code>[DeleteCampaignErrorBody](ahasend/errors/delete_campaign_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def duplicate_campaign(account_id: UUID, campaign_id: UUID, *, idempotency_key: str | None = None, body: DuplicateCampaignRequest | DuplicateCampaignRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Campaign, DuplicateCampaignErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Makes a new draft from a campaign in any status: a copy of its
design, its subject, preview text, sender and reply-to address, and
its lists that still exist, in the same order. The copy's design is
its own.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.campaigns.with_raw_response.duplicate_campaign(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Campaign
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DuplicateCampaignErrorBody
```

**Async**

```python
result = await async_client.campaigns.with_raw_response.duplicate_campaign(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Campaign
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DuplicateCampaignErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>campaign_id</code> | <code>UUID</code> | Campaign ID |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[DuplicateCampaignRequest](ahasend/models/duplicate_campaign_request.py) \| [DuplicateCampaignRequestDict](ahasend/models/duplicate_campaign_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Campaign](ahasend/models/campaign.py), [DuplicateCampaignErrorBody](ahasend/errors/duplicate_campaign_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Campaign](ahasend/models/campaign.py)</code> -- Campaign duplicated

**On `Failure`**: `error` is <code>[DuplicateCampaignErrorBody](ahasend/errors/duplicate_campaign_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 422, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_campaign(account_id: UUID, campaign_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Campaign, GetCampaignErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns one of the account's campaigns with its lists, its content
and, for a draft, the issues that keep it from being sent.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.campaigns.with_raw_response.get_campaign(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Campaign
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCampaignErrorBody
```

**Async**

```python
result = await async_client.campaigns.with_raw_response.get_campaign(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Campaign
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCampaignErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>campaign_id</code> | <code>UUID</code> | Campaign ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Campaign](ahasend/models/campaign.py), [GetCampaignErrorBody](ahasend/errors/get_campaign_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Campaign](ahasend/models/campaign.py)</code> -- Campaign

**On `Failure`**: `error` is <code>[GetCampaignErrorBody](ahasend/errors/get_campaign_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_campaign_stats(account_id: UUID, campaign_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CampaignStats, GetCampaignStatsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the numbers of a campaign: its live counters, its stored
report and the rates from both, the numbers the dashboard's report
shows. The stored report is recounted from time to time; a request
that finds it missing or old asks for a recount and answers what is
stored.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.campaigns.with_raw_response.get_campaign_stats(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CampaignStats
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCampaignStatsErrorBody
```

**Async**

```python
result = await async_client.campaigns.with_raw_response.get_campaign_stats(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CampaignStats
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCampaignStatsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>campaign_id</code> | <code>UUID</code> | Campaign ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[CampaignStats](ahasend/models/campaign_stats.py), [GetCampaignStatsErrorBody](ahasend/errors/get_campaign_stats_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CampaignStats](ahasend/models/campaign_stats.py)</code> -- Campaign stats

**On `Failure`**: `error` is <code>[GetCampaignStatsErrorBody](ahasend/errors/get_campaign_stats_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_campaign_recipients(account_id: UUID, campaign_id: UUID, *, status: str | None = None, bounce_classification: str | None = None, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PaginatedCampaignRecipientsResponse, ListCampaignRecipientsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a cursor-paginated list of a campaign's recipients in one
status or with one bounce classification, by contact ID, the highest
first. Send exactly one of `status` and `bounce_classification`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.campaigns.with_raw_response.list_campaign_recipients(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedCampaignRecipientsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCampaignRecipientsErrorBody
```

**Async**

```python
result = await async_client.campaigns.with_raw_response.list_campaign_recipients(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedCampaignRecipientsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCampaignRecipientsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>campaign_id</code> | <code>UUID</code> | Campaign ID |
| <code>status</code> | <code>str \| None</code> | A status as a key of the stats' `by_status` names it, such as `Queued`, `Delivered` or `Administratively Bounced`.<br>**Default**: <code>None</code> |
| <code>bounce_classification</code> | <code>str \| None</code> | A key of the stats' `by_bounce_classification`, except `Unknown`, which has no recipient page.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return (1-100)<br>**Default**: <code>100</code> |
| <code>after</code> | <code>str \| None</code> | Pagination cursor for the next page. Provide the value from `next_cursor` in the response.<br>**Default**: <code>None</code> |
| <code>before</code> | <code>str \| None</code> | Pagination cursor for the previous page. Provide the value from `previous_cursor` in the response. An empty page past the last recipient has no `previous_cursor`; read the first page with no cursor.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[PaginatedCampaignRecipientsResponse](ahasend/models/paginated_campaign_recipients_response.py), [ListCampaignRecipientsErrorBody](ahasend/errors/list_campaign_recipients_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PaginatedCampaignRecipientsResponse](ahasend/models/paginated_campaign_recipients_response.py)</code> -- Paginated campaign recipients

**On `Failure`**: `error` is <code>[ListCampaignRecipientsErrorBody](ahasend/errors/list_campaign_recipients_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_campaigns(account_id: UUID, *, status: CampaignStatusOrStr | None = None, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PaginatedCampaignsResponse, ListCampaignsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a cursor-paginated list of the account's marketing campaigns,
newest first. Each campaign is listed without its lists, content and
issues; Get Campaign returns them.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.campaigns.with_raw_response.list_campaigns(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedCampaignsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCampaignsErrorBody
```

**Async**

```python
result = await async_client.campaigns.with_raw_response.list_campaigns(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedCampaignsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCampaignsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>status</code> | <code>[CampaignStatusOrStr](ahasend/models/enums/campaign_status.py) \| None</code> | Only campaigns in this status.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return (1-100)<br>**Default**: <code>100</code> |
| <code>after</code> | <code>str \| None</code> | Pagination cursor for the next page. Provide the value from `next_cursor` in the response.<br>**Default**: <code>None</code> |
| <code>before</code> | <code>str \| None</code> | Pagination cursor for the previous page. Provide the value from `previous_cursor` in the response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[PaginatedCampaignsResponse](ahasend/models/paginated_campaigns_response.py), [ListCampaignsErrorBody](ahasend/errors/list_campaigns_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PaginatedCampaignsResponse](ahasend/models/paginated_campaigns_response.py)</code> -- Paginated campaigns

**On `Failure`**: `error` is <code>[ListCampaignsErrorBody](ahasend/errors/list_campaigns_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def send_campaign(account_id: UUID, campaign_id: UUID, *, idempotency_key: str | None = None, body: SendCampaignRequest | SendCampaignRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CampaignSend, SendCampaignErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends a draft campaign now, or at `send_at`. A campaign with any
issue is refused with the issues. The send then checks what would
stop the campaign at its send time: its sender domain must still be
verified and not paused, the account must be able to send, and its
lists must have subscribed contacts. For a send at a later time, a
block that a payment or the next billing period can clear is a
warning instead of a refusal.

The campaign moves to `validating` and goes through the same list
validation and review as a send from the dashboard, which move it on
from there. Read `status` and `status_reason` with Get Campaign. To
change the send time, unschedule the campaign and send it again.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.campaigns.with_raw_response.send_campaign(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CampaignSend
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendCampaignErrorBody
```

**Async**

```python
result = await async_client.campaigns.with_raw_response.send_campaign(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CampaignSend
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendCampaignErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>campaign_id</code> | <code>UUID</code> | Campaign ID |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[SendCampaignRequest](ahasend/models/send_campaign_request.py) \| [SendCampaignRequestDict](ahasend/models/send_campaign_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[CampaignSend](ahasend/models/campaign_send.py), [SendCampaignErrorBody](ahasend/errors/send_campaign_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CampaignSend](ahasend/models/campaign_send.py)</code> -- The send was accepted. The campaign is in `validating`, as the send left it.

**On `Failure`**: `error` is <code>[SendCampaignErrorBody](ahasend/errors/send_campaign_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CampaignNotReady](ahasend/models/campaign_not_ready.py)</code> |
| 401, 403, 404, 409, 422, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def test_campaign(account_id: UUID, campaign_id: UUID, body: TestCampaignRequest | TestCampaignRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CampaignTest, TestCampaignErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends a test of a draft campaign to up to 5 addresses. Each address
gets the design with placeholders for the contact's fields; its
links lead to a contact that does not exist. A campaign with any
issue but `unsubscribe_link_missing` is refused with the issues.

An account can send 50 test emails per day (UTC), counted per
address, from the API and the dashboard together. An address the
mail server refused still counts; a test that sent nothing (502)
does not.

With an `Idempotency-Key`, a 2xx answer is stored and replayed, so a
retry with the same key sends nothing again. Unlike other
operations, a 4xx answer is not stored: it releases the key, so a
retry with the same key, for example after the daily limit resets,
is answered afresh.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.campaigns.with_raw_response.test_campaign(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    TestCampaignRequest(to=["some example string"]),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CampaignTest
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestCampaignErrorBody
```

**Async**

```python
result = await async_client.campaigns.with_raw_response.test_campaign(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    TestCampaignRequest(to=["some example string"]),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CampaignTest
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestCampaignErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>campaign_id</code> | <code>UUID</code> | Campaign ID |
| <code>body</code> | <code>[TestCampaignRequest](ahasend/models/test_campaign_request.py) \| [TestCampaignRequestDict](ahasend/models/test_campaign_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[CampaignTest](ahasend/models/campaign_test.py), [TestCampaignErrorBody](ahasend/errors/test_campaign_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CampaignTest](ahasend/models/campaign_test.py)</code> -- What the test send did. With `result_unknown`, the test may have gone out.

**On `Failure`**: `error` is <code>[TestCampaignErrorBody](ahasend/errors/test_campaign_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CampaignNotReady](ahasend/models/campaign_not_ready.py)</code> |
| 401, 403, 404, 409, 422, 429, 500, 502, 503 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def unschedule_campaign(account_id: UUID, campaign_id: UUID, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Campaign, UnscheduleCampaignErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a `validating` or `scheduled` campaign to `draft`: it cancels
the list validation that runs, or the scheduled send. A campaign that
has queued mail, or that is in any other status, cannot be
unscheduled. The request takes no body.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.campaigns.with_raw_response.unschedule_campaign(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Campaign
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnscheduleCampaignErrorBody
```

**Async**

```python
result = await async_client.campaigns.with_raw_response.unschedule_campaign(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Campaign
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnscheduleCampaignErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>campaign_id</code> | <code>UUID</code> | Campaign ID |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Campaign](ahasend/models/campaign.py), [UnscheduleCampaignErrorBody](ahasend/errors/unschedule_campaign_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Campaign](ahasend/models/campaign.py)</code> -- The campaign, back in `draft`

**On `Failure`**: `error` is <code>[UnscheduleCampaignErrorBody](ahasend/errors/unschedule_campaign_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 422, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_campaign(account_id: UUID, campaign_id: UUID, body: UpdateCampaignRequest | UpdateCampaignRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Campaign, UpdateCampaignErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes a draft campaign. A field the request leaves out is neither
changed nor checked, and `null` clears `subject`, `preheader`, `from`
and `reply_to`. A campaign that is not a draft cannot be changed.

The change waits for any other change of the same campaign, from the
dashboard or the API, and a send that starts after it reads it. The
design of a `simple` campaign can be changed only in the dashboard:
send only `content.text` for one. Between this request and a
dashboard editor open on the same campaign, the later design save
wins.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.campaigns.with_raw_response.update_campaign(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UpdateCampaignRequest(),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Campaign
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCampaignErrorBody
```

**Async**

```python
result = await async_client.campaigns.with_raw_response.update_campaign(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UpdateCampaignRequest(),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Campaign
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCampaignErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>campaign_id</code> | <code>UUID</code> | Campaign ID |
| <code>body</code> | <code>[UpdateCampaignRequest](ahasend/models/update_campaign_request.py) \| [UpdateCampaignRequestDict](ahasend/models/update_campaign_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Campaign](ahasend/models/campaign.py), [UpdateCampaignErrorBody](ahasend/errors/update_campaign_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Campaign](ahasend/models/campaign.py)</code> -- Campaign updated

**On `Failure`**: `error` is <code>[UpdateCampaignErrorBody](ahasend/errors/update_campaign_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 422, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Contacts

> Source: [Contacts](ahasend/apis/contacts.py)

<details>
<summary><code>def batch_upsert_contacts(account_id: UUID, body: BatchUpsertContactsRequest | BatchUpsertContactsRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchUpsertContactsResponse, BatchUpsertContactsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Synchronously creates or updates one through 1,000 account-global
contacts. Duplicate normalized emails all fail without application;
deterministic record failures do not block valid records. Successful
effects and the optional idempotency replay response commit atomically
and use the ordinary 24-hour replay window. Malformed, empty, and
over-cap request 400s are also deterministic and replayable. Reusing a
key with a different method, resolved path, or semantic JSON payload
returns 422. An identical keyed request replays the same status and a
semantically equivalent JSON response.

Measured pacing guidance: batch size is a cap, not a throughput target.
Measure end-to-end latency with representative data, submit the next
synchronous batch only after the previous response, and reduce batch
size or pace requests when latency grows. Honor 429 responses before
continuing; the API makes no fixed throughput guarantee.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contacts.with_raw_response.batch_upsert_contacts(
    UUID("00000000-0000-0000-0000-000000000000"),
    BatchUpsertContactsRequest(data=[BatchUpsertContactInput(email="user@example.com")]),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchUpsertContactsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchUpsertContactsErrorBody
```

**Async**

```python
result = await async_client.contacts.with_raw_response.batch_upsert_contacts(
    UUID("00000000-0000-0000-0000-000000000000"),
    BatchUpsertContactsRequest(data=[BatchUpsertContactInput(email="user@example.com")]),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchUpsertContactsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchUpsertContactsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Value sent with the request. |
| <code>body</code> | <code>[BatchUpsertContactsRequest](ahasend/models/batch_upsert_contacts_request.py) \| [BatchUpsertContactsRequestDict](ahasend/models/batch_upsert_contacts_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[BatchUpsertContactsResponse](ahasend/models/batch_upsert_contacts_response.py), [BatchUpsertContactsErrorBody](ahasend/errors/batch_upsert_contacts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchUpsertContactsResponse](ahasend/models/batch_upsert_contacts_response.py)</code> -- Ordered per-contact outcomes

**On `Failure`**: `error` is <code>[BatchUpsertContactsErrorBody](ahasend/errors/batch_upsert_contacts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 422, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_contact(account_id: UUID, body: CreateContactRequest | CreateContactRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Contact, CreateContactErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates one account-global contact with no list membership. Email is
trimmed and lowercased. Writable attributes must match the account's
dashboard-managed definitions; validation, membership, and activity
fields are response-only. The contact cannot be campaign-targeted until
it is added to a list with the Lists endpoints. This operation does not
read or change suppression records.

The optional `Idempotency-Key` follows the ordinary 24-hour v2 replay contract.
Successful 201, controller-produced deterministic 400, and duplicate
contact 409 outcomes are stored for 24 hours. An identical request
replays the same status and semantically equivalent JSON body with
`Idempotent-Replayed: true`. Authentication, authorization, rate-limit,
payload-mismatch, and server-error responses are not stored. Reusing
the key with a different method, resolved path, or semantic JSON payload
returns 422.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contacts.with_raw_response.create_contact(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateContactRequest(email="user@example.com"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Contact
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateContactErrorBody
```

**Async**

```python
result = await async_client.contacts.with_raw_response.create_contact(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateContactRequest(email="user@example.com"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Contact
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>body</code> | <code>[CreateContactRequest](ahasend/models/create_contact_request.py) \| [CreateContactRequestDict](ahasend/models/create_contact_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Contact](ahasend/models/contact.py), [CreateContactErrorBody](ahasend/errors/create_contact_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Contact](ahasend/models/contact.py)</code> -- Contact created successfully

**On `Failure`**: `error` is <code>[CreateContactErrorBody](ahasend/errors/create_contact_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 422, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_contact(account_id: UUID, id_or_email: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessResponse, DeleteContactErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Permanently deletes one account-scoped contact. UUID-shaped path values
resolve by ID; all other values resolve by trimmed, lowercased email;
email identifiers must be percent-encoded exactly once as URL path
segments.

This is destructive history removal. Running and paused workflow
instances and their active jobs are cancelled, while the cancelled
workflow rows and events remain for audit. The contact and its
unsubscribe record, list memberships, campaign-recipient records, opens,
and clicks are permanently removed by cascades. Complaint, permanent,
and protected suppressions remain byte-for-byte unchanged. Prefer unsubscribe over
delete when the intent is only to prevent marketing delivery.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contacts.with_raw_response.delete_contact(
    UUID("00000000-0000-0000-0000-000000000000"), "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContactErrorBody
```

**Async**

```python
result = await async_client.contacts.with_raw_response.delete_contact(
    UUID("00000000-0000-0000-0000-000000000000"), "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>id_or_email</code> | <code>str</code> | Contact UUID or email address. Percent-encode an email exactly once<br>as a path segment; SDK callers pass the raw email value. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SuccessResponse](ahasend/models/success_response.py), [DeleteContactErrorBody](ahasend/errors/delete_contact_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Contact deleted

**On `Failure`**: `error` is <code>[DeleteContactErrorBody](ahasend/errors/delete_contact_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contact(account_id: UUID, id_or_email: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Contact, GetContactErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns one account-scoped contact. UUID-shaped values resolve by ID;
all other values resolve by trimmed, lowercased email. Email identifiers
must be percent-encoded exactly once as URL path segments; pass a raw
email to SDKs, including addresses such as `user+tag@example.com`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contacts.with_raw_response.get_contact(
    UUID("00000000-0000-0000-0000-000000000000"), "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Contact
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactErrorBody
```

**Async**

```python
result = await async_client.contacts.with_raw_response.get_contact(
    UUID("00000000-0000-0000-0000-000000000000"), "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Contact
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>id_or_email</code> | <code>str</code> | Contact UUID or email address. Percent-encode an email exactly once<br>as a path segment; SDK callers pass the raw email value. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Contact](ahasend/models/contact.py), [GetContactErrorBody](ahasend/errors/get_contact_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Contact](ahasend/models/contact.py)</code> -- Contact

**On `Failure`**: `error` is <code>[GetContactErrorBody](ahasend/errors/get_contact_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contacts(account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, email: EmailStr | None = None, status: StatusOrStr | None = None, subscribed: bool | None = None, from_time: RFC3339DateTime | None = None, to_time: RFC3339DateTime | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PaginatedContactsResponse, GetContactsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns account-global contacts in newest-first `(created_at, id)` order.
`after` and `before` are mutually exclusive. Attribute values are
recursive legacy JSON; they are intentionally broader than canonical
values accepted by contact writes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contacts.with_raw_response.get_contacts(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedContactsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactsErrorBody
```

**Async**

```python
result = await async_client.contacts.with_raw_response.get_contacts(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedContactsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>limit</code> | <code>int \| None</code> | Maximum number of contacts to return<br>**Default**: <code>100</code> |
| <code>after</code> | <code>str \| None</code> | Cursor for the next page; cannot be combined with `before`<br>**Default**: <code>None</code> |
| <code>before</code> | <code>str \| None</code> | Cursor for the previous page; cannot be combined with `after`<br>**Default**: <code>None</code> |
| <code>email</code> | <code>EmailStr \| None</code> | Normalized exact email filter<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusOrStr](ahasend/models/enums/status.py) \| None</code> | Contact status filter<br>**Default**: <code>None</code> |
| <code>subscribed</code> | <code>bool \| None</code> | Filter by global subscription state<br>**Default**: <code>None</code> |
| <code>from_time</code> | <code>RFC3339DateTime \| None</code> | Include contacts created at or after this RFC3339 time<br>**Default**: <code>None</code> |
| <code>to_time</code> | <code>RFC3339DateTime \| None</code> | Include contacts created at or before this RFC3339 time<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[PaginatedContactsResponse](ahasend/models/paginated_contacts_response.py), [GetContactsErrorBody](ahasend/errors/get_contacts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PaginatedContactsResponse](ahasend/models/paginated_contacts_response.py)</code> -- Paginated contacts

**On `Failure`**: `error` is <code>[GetContactsErrorBody](ahasend/errors/get_contacts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_contact(account_id: UUID, id_or_email: str, body: UpdateContactRequest | UpdateContactRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Contact, UpdateContactErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Partially updates one account-scoped contact. UUID-shaped path values
resolve by ID; all other values resolve by trimmed, lowercased email.
Email identifiers must be percent-encoded exactly once as URL path
segments. A null attribute member deletes that key; the other writable
values remain canonical and dashboard-definition driven. Subscription
changes are independent of suppression records.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contacts.with_raw_response.update_contact(
    UUID("00000000-0000-0000-0000-000000000000"), "some example string", UpdateContactRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Contact
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateContactErrorBody
```

**Async**

```python
result = await async_client.contacts.with_raw_response.update_contact(
    UUID("00000000-0000-0000-0000-000000000000"), "some example string", UpdateContactRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Contact
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>id_or_email</code> | <code>str</code> | Contact UUID or email address. Percent-encode an email exactly once<br>as a path segment; SDK callers pass the raw email value. |
| <code>body</code> | <code>[UpdateContactRequest](ahasend/models/update_contact_request.py) \| [UpdateContactRequestDict](ahasend/models/update_contact_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Contact](ahasend/models/contact.py), [UpdateContactErrorBody](ahasend/errors/update_contact_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Contact](ahasend/models/contact.py)</code> -- Updated contact

**On `Failure`**: `error` is <code>[UpdateContactErrorBody](ahasend/errors/update_contact_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Domains

> Source: [Domains](ahasend/apis/domains.py)

<details>
<summary><code>def check_domain_dns(account_id: UUID, domain: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Domain, CheckDomainDnsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Triggers a DNS validation check for the domain. If the domain was checked within the last 60 seconds, the cached validation result is returned instead of performing a fresh lookup.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.check_domain_dns(UUID("00000000-0000-0000-0000-000000000000"), "example.com")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Domain
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CheckDomainDnsErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.check_domain_dns(
    UUID("00000000-0000-0000-0000-000000000000"), "example.com"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Domain
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CheckDomainDnsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>domain</code> | <code>str</code> | Domain name |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Domain](ahasend/models/domain.py), [CheckDomainDnsErrorBody](ahasend/errors/check_domain_dns_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Domain](ahasend/models/domain.py)</code> -- Domain DNS status

**On `Failure`**: `error` is <code>[CheckDomainDnsErrorBody](ahasend/errors/check_domain_dns_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 500, 503 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_domain(account_id: UUID, body: CreateDomainRequest | CreateDomainRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Domain, CreateDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new domain

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.create_domain(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateDomainRequest(domain="example.com"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Domain
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.create_domain(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateDomainRequest(domain="example.com"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Domain
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>body</code> | <code>[CreateDomainRequest](ahasend/models/create_domain_request.py) \| [CreateDomainRequestDict](ahasend/models/create_domain_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Domain](ahasend/models/domain.py), [CreateDomainErrorBody](ahasend/errors/create_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Domain](ahasend/models/domain.py)</code> -- Domain created successfully

**On `Failure`**: `error` is <code>[CreateDomainErrorBody](ahasend/errors/create_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 422, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_domain(account_id: UUID, domain: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessResponse, DeleteDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a domain

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.delete_domain(UUID("00000000-0000-0000-0000-000000000000"), "example.com")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.delete_domain(
    UUID("00000000-0000-0000-0000-000000000000"), "example.com"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>domain</code> | <code>str</code> | Domain name |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SuccessResponse](ahasend/models/success_response.py), [DeleteDomainErrorBody](ahasend/errors/delete_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Domain deleted successfully

**On `Failure`**: `error` is <code>[DeleteDomainErrorBody](ahasend/errors/delete_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_domain(account_id: UUID, domain: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Domain, GetDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a specific domain by name

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.get_domain(UUID("00000000-0000-0000-0000-000000000000"), "example.com")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Domain
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.get_domain(
    UUID("00000000-0000-0000-0000-000000000000"), "example.com"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Domain
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>domain</code> | <code>str</code> | Domain name |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Domain](ahasend/models/domain.py), [GetDomainErrorBody](ahasend/errors/get_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Domain](ahasend/models/domain.py)</code> -- Domain details

**On `Failure`**: `error` is <code>[GetDomainErrorBody](ahasend/errors/get_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_domains(account_id: UUID, *, dns_valid: bool | None = None, sending_type: SendingTypeGetDomainsOrStr | None = None, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PaginatedDomainsResponse, GetDomainsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of domains for the account

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.get_domains(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedDomainsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainsErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.get_domains(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedDomainsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>dns_valid</code> | <code>bool \| None</code> | Filter results by DNS validation status<br>**Default**: <code>None</code> |
| <code>sending_type</code> | <code>[SendingTypeGetDomainsOrStr](ahasend/models/enums/sending_type_get_domains.py) \| None</code> | Filter results by sending type<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return (1-100)<br>**Default**: <code>100</code> |
| <code>after</code> | <code>str \| None</code> | Pagination cursor for the next page. Provide the value provided in `next_cursor` from the response.<br>**Default**: <code>None</code> |
| <code>before</code> | <code>str \| None</code> | Pagination cursor for the previous page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[PaginatedDomainsResponse](ahasend/models/paginated_domains_response.py), [GetDomainsErrorBody](ahasend/errors/get_domains_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PaginatedDomainsResponse](ahasend/models/paginated_domains_response.py)</code> -- List of domains

**On `Failure`**: `error` is <code>[GetDomainsErrorBody](ahasend/errors/get_domains_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_domain(account_id: UUID, domain: str, body: UpdateDomainRequest | UpdateDomainRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Domain, UpdateDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates DNS domain settings such as custom subdomains and DKIM rotation interval.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.update_domain(
    UUID("00000000-0000-0000-0000-000000000000"), "example.com", UpdateDomainRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Domain
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDomainErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.update_domain(
    UUID("00000000-0000-0000-0000-000000000000"), "example.com", UpdateDomainRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Domain
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>domain</code> | <code>str</code> | Domain name |
| <code>body</code> | <code>[UpdateDomainRequest](ahasend/models/update_domain_request.py) \| [UpdateDomainRequestDict](ahasend/models/update_domain_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Domain](ahasend/models/domain.py), [UpdateDomainErrorBody](ahasend/errors/update_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Domain](ahasend/models/domain.py)</code> -- Domain updated successfully

**On `Failure`**: `error` is <code>[UpdateDomainErrorBody](ahasend/errors/update_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EmailApi

> Source: [EmailApi](ahasend/apis/email_api.py)

<details>
<summary><code>def send_email(body: Email | EmailDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessfulResponse, SendEmailErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

You can send emails to up to 100 recipients using this API at the same time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.email_api.with_raw_response.send_email(
    Email(
        from_=ContactAhaSendEmailApi(email="some example string"),
        recipients=[ContactAhaSendEmailApi(email="some example string")],
        content=Content(subject="some example string"),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessfulResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendEmailErrorBody
```

**Async**

```python
result = await async_client.email_api.with_raw_response.send_email(
    Email(
        from_=ContactAhaSendEmailApi(email="some example string"),
        recipients=[ContactAhaSendEmailApi(email="some example string")],
        content=Content(subject="some example string"),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessfulResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendEmailErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Email](ahasend/models/email.py) \| [EmailDict](ahasend/models/email.py)</code> | Email object. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SuccessfulResponse](ahasend/models/successful_response.py), [SendEmailErrorBody](ahasend/errors/send_email_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuccessfulResponse](ahasend/models/successful_response.py)</code> -- Request was accepted. This doesn't necessarily mean immediate delivery or even queueing of the emails for delivery. It just means that the request was well-formed and accepted, but you need to check the response for success_count and fail_count to make sure about the status of your request.

**On `Failure`**: `error` is <code>[SendEmailErrorBody](ahasend/errors/send_email_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestResponse](ahasend/models/bad_request_response.py)</code> |
| 403 | <code>[AccessDeniedResponse](ahasend/models/access_denied_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Lists

> Source: [Lists](ahasend/apis/lists.py)

<details>
<summary><code>def batch_add_list_contacts(account_id: UUID, list_id: UUID, body: BatchAddListContactsRequest | BatchAddListContactsRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchAddListContactsResponse, BatchAddListContactsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Synchronously adds one through 1,000 existing contacts to one list.
This operation only ever inserts: an entry whose membership already
exists is reported `already_member` and the stored row is left exactly
as it stands, whatever its status, so bulk work can never erase an
unsubscribe. A membership it creates is `confirmed`. No contact is
created, and an entry naming nobody in this account is reported
`not_found`.

One malformed entry does not cost the others their result. An entry is
reported `invalid` when it is not an object, names neither or both of
`email` and `id`, carries any other property, holds an `id` that is
not a string or not a UUID, or an `email` that is not a string or fails
the validation contact writes apply, or repeats an identifier another
entry already used. Duplicates are
counted on the normalized identifier, so `A@x.com` and `a@x.com` are
one identifier and both entries fail. A contact named twice by
different kinds of identifier is settled by payload order: the earliest
position that would create the membership takes `added`, and every
later one takes `already_member`. An unknown property beside `data` is
still a 400 for the whole request.

The memberships and the optional idempotency replay response commit
atomically and use the ordinary 24-hour replay window. Every status
this operation's handler produces is stored and replayable: the 200,
the 404 for a list that is not there, and each of the 400s below.
Reusing a key with a different method, resolved path, or semantic JSON
payload returns 422. An identical keyed request replays the same status
and a semantically equivalent JSON response.

Measured pacing guidance: batch size is a cap, not a throughput target.
Measure end-to-end latency with representative data, submit the next
synchronous batch only after the previous response, and reduce batch
size or pace requests when latency grows. Honor 429 responses before
continuing; the API makes no fixed throughput guarantee.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lists.with_raw_response.batch_add_list_contacts(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    BatchAddListContactsRequest(data=[BatchAddListContactInput()]),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchAddListContactsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchAddListContactsErrorBody
```

**Async**

```python
result = await async_client.lists.with_raw_response.batch_add_list_contacts(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    BatchAddListContactsRequest(data=[BatchAddListContactInput()]),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchAddListContactsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchAddListContactsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>list_id</code> | <code>UUID</code> | List ID |
| <code>body</code> | <code>[BatchAddListContactsRequest](ahasend/models/batch_add_list_contacts_request.py) \| [BatchAddListContactsRequestDict](ahasend/models/batch_add_list_contacts_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[BatchAddListContactsResponse](ahasend/models/batch_add_list_contacts_response.py), [BatchAddListContactsErrorBody](ahasend/errors/batch_add_list_contacts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchAddListContactsResponse](ahasend/models/batch_add_list_contacts_response.py)</code> -- Ordered per-entry outcomes

**On `Failure`**: `error` is <code>[BatchAddListContactsErrorBody](ahasend/errors/batch_add_list_contacts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 422, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_list(account_id: UUID, body: CreateContactListRequest | CreateContactListRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ContactList, CreateListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates one list. Lists are static, private, and single opt-in, and
names are not unique within an account. A new list has no members, so
its `contact_count` is 0.

The optional `Idempotency-Key` follows the ordinary 24-hour v2 replay
contract. An identical request replays the same status and semantically
equivalent JSON body with `Idempotent-Replayed: true`. Reusing the key
with a different method, resolved path, or semantic JSON payload
returns 422.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lists.with_raw_response.create_list(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateContactListRequest(name="some example string"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ContactList
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateListErrorBody
```

**Async**

```python
result = await async_client.lists.with_raw_response.create_list(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateContactListRequest(name="some example string"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ContactList
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>body</code> | <code>[CreateContactListRequest](ahasend/models/create_contact_list_request.py) \| [CreateContactListRequestDict](ahasend/models/create_contact_list_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[ContactList](ahasend/models/contact_list.py), [CreateListErrorBody](ahasend/errors/create_list_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ContactList](ahasend/models/contact_list.py)</code> -- List created successfully

**On `Failure`**: `error` is <code>[CreateListErrorBody](ahasend/errors/create_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 422, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_list(account_id: UUID, list_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessResponse, DeleteListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Soft-deletes one account-scoped list. The list stops being readable and
stops contributing recipients to any campaign, but every membership row
is kept, so deleting a list never discards the record that someone
unsubscribed from it or reported it as spam. Those memberships stop
being readable with the list: this list answers 404 afterwards, and it
no longer appears among a contact's lists.

Deleting a list that is already gone returns 404, so a client retrying
to convergence converges.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lists.with_raw_response.delete_list(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteListErrorBody
```

**Async**

```python
result = await async_client.lists.with_raw_response.delete_list(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>list_id</code> | <code>UUID</code> | List ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SuccessResponse](ahasend/models/success_response.py), [DeleteListErrorBody](ahasend/errors/delete_list_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- List deleted

**On `Failure`**: `error` is <code>[DeleteListErrorBody](ahasend/errors/delete_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_list_contact(account_id: UUID, list_id: UUID, id_or_email: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessResponse, DeleteListContactErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one contact from one list. UUID-shaped path values resolve by
ID; all other values resolve by trimmed, lowercased email. Email
identifiers must be percent-encoded exactly once as URL path segments;
pass a raw email to SDKs, including addresses such as
`user+tag@example.com`.

This deletes the membership row, and with it any record that the
contact unsubscribed from this list, so re-adding them later is silent.
Prefer unsubscribe over delete when the intent is only to prevent
marketing delivery: `PUT` the same path with
`{"subscription_status": "unsubscribed"}` instead, which is reversible
and keeps the record. A `complained` membership, one whose contact
reported the list as spam, cannot be removed and returns 409, so the
contact cannot be added back as `confirmed`. Removing a membership that
is not there returns 404.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lists.with_raw_response.delete_list_contact(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000"), "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteListContactErrorBody
```

**Async**

```python
result = await async_client.lists.with_raw_response.delete_list_contact(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000"), "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteListContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>list_id</code> | <code>UUID</code> | List ID |
| <code>id_or_email</code> | <code>str</code> | Contact UUID or email address. Percent-encode an email exactly once<br>as a path segment; SDK callers pass the raw email value. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SuccessResponse](ahasend/models/success_response.py), [DeleteListContactErrorBody](ahasend/errors/delete_list_contact_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Contact removed from the list

**On `Failure`**: `error` is <code>[DeleteListContactErrorBody](ahasend/errors/delete_list_contact_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contact_lists(account_id: UUID, id_or_email: str, *, limit: int | None = 100, after: str | None = None, before: str | None = None, subscription_status: SubscriptionStatusVariantIvzoybOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PaginatedListContactsResponse, GetContactListsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the lists one contact is on, newest first on the membership's
own `(created_at, id)`. Each item carries the membership with the list
embedded, and soft-deleted lists are excluded. This is the reverse of
`GET /v2/accounts/{account_id}/lists/{list_id}/contacts`, and the only
way to answer what one person is subscribed to without walking every
list. `after` and `before` are mutually exclusive.

UUID-shaped path values resolve by ID; all other values resolve by
trimmed, lowercased email. Email identifiers must be percent-encoded
exactly once as URL path segments; pass a raw email to SDKs, including
addresses such as `user+tag@example.com`.

To stop marketing mail to someone everywhere at once, `PUT
/v2/accounts/{account_id}/contacts/{id_or_email}` with
`{"unsubscribed": true}`; there is no remove-from-all-lists operation.
That is an account-wide verdict campaigns honour, and it does not
change any membership here: every row still reads back with the status
it holds, though the contact no longer counts toward any list's
`contact_count`. To record the decision on one list, `PUT` that
membership with `{"subscription_status": "unsubscribed"}`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lists.with_raw_response.get_contact_lists(
    UUID("00000000-0000-0000-0000-000000000000"), "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedListContactsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactListsErrorBody
```

**Async**

```python
result = await async_client.lists.with_raw_response.get_contact_lists(
    UUID("00000000-0000-0000-0000-000000000000"), "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedListContactsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactListsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>id_or_email</code> | <code>str</code> | Contact UUID or email address. Percent-encode an email exactly once<br>as a path segment; SDK callers pass the raw email value. |
| <code>limit</code> | <code>int \| None</code> | Maximum number of memberships to return<br>**Default**: <code>100</code> |
| <code>after</code> | <code>str \| None</code> | Cursor for the next page; cannot be combined with `before`<br>**Default**: <code>None</code> |
| <code>before</code> | <code>str \| None</code> | Cursor for the previous page; cannot be combined with `after`<br>**Default**: <code>None</code> |
| <code>subscription_status</code> | <code>[SubscriptionStatusVariantIvzoybOrStr](ahasend/models/enums/subscription_status_variant_ivzoyb.py) \| None</code> | Per-list consent filter<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[PaginatedListContactsResponse](ahasend/models/paginated_list_contacts_response.py), [GetContactListsErrorBody](ahasend/errors/get_contact_lists_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PaginatedListContactsResponse](ahasend/models/paginated_list_contacts_response.py)</code> -- Paginated list memberships, each with its list embedded

**On `Failure`**: `error` is <code>[GetContactListsErrorBody](ahasend/errors/get_contact_lists_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_list(account_id: UUID, list_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ContactList, GetListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns one account-scoped list, including `contact_count`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lists.with_raw_response.get_list(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ContactList
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetListErrorBody
```

**Async**

```python
result = await async_client.lists.with_raw_response.get_list(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ContactList
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>list_id</code> | <code>UUID</code> | List ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[ContactList](ahasend/models/contact_list.py), [GetListErrorBody](ahasend/errors/get_list_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ContactList](ahasend/models/contact_list.py)</code> -- List

**On `Failure`**: `error` is <code>[GetListErrorBody](ahasend/errors/get_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_list_contacts(account_id: UUID, list_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, subscription_status: SubscriptionStatusVariantIvzoybOrStr | None = None, email: EmailStr | None = None, include_contacts: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PaginatedListContactsResponse, GetListContactsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns one list's members, newest first on the membership's own
`(created_at, id)`. Each item carries the membership, its `contact_id`,
and the contact's normalized email; `include_contacts=true` embeds the
whole contact and additionally requires the `contacts:read` scope.
`after` and `before` are mutually exclusive.

`subscription_status=confirmed` answers who a campaign on this list can
reach, subject to the account-wide checks campaign initialization also
applies. The filter accepts `complained` as well, because such a
membership exists and must be findable even though no caller can write
that status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lists.with_raw_response.get_list_contacts(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedListContactsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetListContactsErrorBody
```

**Async**

```python
result = await async_client.lists.with_raw_response.get_list_contacts(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedListContactsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetListContactsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>list_id</code> | <code>UUID</code> | List ID |
| <code>limit</code> | <code>int \| None</code> | Maximum number of memberships to return<br>**Default**: <code>100</code> |
| <code>after</code> | <code>str \| None</code> | Cursor for the next page; cannot be combined with `before`<br>**Default**: <code>None</code> |
| <code>before</code> | <code>str \| None</code> | Cursor for the previous page; cannot be combined with `after`<br>**Default**: <code>None</code> |
| <code>subscription_status</code> | <code>[SubscriptionStatusVariantIvzoybOrStr](ahasend/models/enums/subscription_status_variant_ivzoyb.py) \| None</code> | Per-list consent filter<br>**Default**: <code>None</code> |
| <code>email</code> | <code>EmailStr \| None</code> | Exact email filter. The value is normalized before it is<br>compared, so one that is empty or all whitespace filters nothing<br>and the full collection is returned. It is compared against the<br>address as stored, so an address that was stored unnormalized<br>renders normalized in this collection and is still not matched by<br>this filter.<br>**Default**: <code>None</code> |
| <code>include_contacts</code> | <code>bool \| None</code> | Embed the whole contact in every item. Requires the `contacts:read`<br>scope in addition to `lists:read`.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[PaginatedListContactsResponse](ahasend/models/paginated_list_contacts_response.py), [GetListContactsErrorBody](ahasend/errors/get_list_contacts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PaginatedListContactsResponse](ahasend/models/paginated_list_contacts_response.py)</code> -- Paginated list memberships

**On `Failure`**: `error` is <code>[GetListContactsErrorBody](ahasend/errors/get_list_contacts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lists(account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, name: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PaginatedContactListsResponse, GetListsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the account's lists in newest-first `(created_at, id)` order.
`after` and `before` are mutually exclusive. Every list carries
`contact_count`, the number of members a campaign to it would reach.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lists.with_raw_response.get_lists(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedContactListsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetListsErrorBody
```

**Async**

```python
result = await async_client.lists.with_raw_response.get_lists(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedContactListsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetListsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>limit</code> | <code>int \| None</code> | Maximum number of lists to return<br>**Default**: <code>100</code> |
| <code>after</code> | <code>str \| None</code> | Cursor for the next page; cannot be combined with `before`<br>**Default**: <code>None</code> |
| <code>before</code> | <code>str \| None</code> | Cursor for the previous page; cannot be combined with `after`<br>**Default**: <code>None</code> |
| <code>name</code> | <code>str \| None</code> | Case-insensitive substring match on the list name. `%`, `_`, and `\`<br>match literally rather than as wildcards. The value is trimmed<br>before it is matched, so one that is empty or all whitespace filters<br>nothing and the full collection is returned.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[PaginatedContactListsResponse](ahasend/models/paginated_contact_lists_response.py), [GetListsErrorBody](ahasend/errors/get_lists_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PaginatedContactListsResponse](ahasend/models/paginated_contact_lists_response.py)</code> -- Paginated lists

**On `Failure`**: `error` is <code>[GetListsErrorBody](ahasend/errors/get_lists_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_list(account_id: UUID, list_id: UUID, body: UpdateContactListRequest | UpdateContactListRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ContactList, UpdateListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Partially updates one account-scoped list. An omitted or null property
leaves the stored value unchanged; a present `tags` array replaces the
stored tags, and an empty one clears them. A stored value that breaks a
bound this API introduces reads back fine and fails only when it is
re-sent here.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lists.with_raw_response.update_list(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UpdateContactListRequest(),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ContactList
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateListErrorBody
```

**Async**

```python
result = await async_client.lists.with_raw_response.update_list(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UpdateContactListRequest(),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ContactList
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>list_id</code> | <code>UUID</code> | List ID |
| <code>body</code> | <code>[UpdateContactListRequest](ahasend/models/update_contact_list_request.py) \| [UpdateContactListRequestDict](ahasend/models/update_contact_list_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[ContactList](ahasend/models/contact_list.py), [UpdateListErrorBody](ahasend/errors/update_list_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ContactList](ahasend/models/contact_list.py)</code> -- Updated list

**On `Failure`**: `error` is <code>[UpdateListErrorBody](ahasend/errors/update_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def upsert_list_contact(account_id: UUID, list_id: UUID, id_or_email: str, body: UpsertListContactRequest | UpsertListContactRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListContact, UpsertListContactErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one existing contact to one list, or updates the membership that
is already there, and returns the membership either way. No contact is
created.

A membership this call creates is `confirmed` unless the body names
another status. On a membership that already exists, a body naming no
status leaves the stored status exactly as it is: a PUT is not an
implicit resubscribe, and naming a status is the deliberate act that
may resubscribe. A write that names the status the membership already
holds changes nothing at all, `updated_at` included, so a retry leaves
the row identical.

`confirmed` sets `subscribed_at` and clears `unsubscribed_at`;
`unsubscribed` sets `unsubscribed_at` and leaves `subscribed_at` as it
was; `unconfirmed` sets neither.

UUID-shaped path values resolve by ID; all other values resolve by
trimmed, lowercased email. Email identifiers must be percent-encoded
exactly once as URL path segments; pass a raw email to SDKs, including
addresses such as `user+tag@example.com`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lists.with_raw_response.upsert_list_contact(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    "some example string",
    UpsertListContactRequest(),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListContact
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpsertListContactErrorBody
```

**Async**

```python
result = await async_client.lists.with_raw_response.upsert_list_contact(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    "some example string",
    UpsertListContactRequest(),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListContact
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpsertListContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>list_id</code> | <code>UUID</code> | List ID |
| <code>id_or_email</code> | <code>str</code> | Contact UUID or email address. Percent-encode an email exactly once<br>as a path segment; SDK callers pass the raw email value. |
| <code>body</code> | <code>[UpsertListContactRequest](ahasend/models/upsert_list_contact_request.py) \| [UpsertListContactRequestDict](ahasend/models/upsert_list_contact_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[ListContact](ahasend/models/list_contact.py), [UpsertListContactErrorBody](ahasend/errors/upsert_list_contact_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListContact](ahasend/models/list_contact.py)</code> -- The membership, whether this request created it or updated one

**On `Failure`**: `error` is <code>[UpsertListContactErrorBody](ahasend/errors/upsert_list_contact_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Messages

> Source: [Messages](ahasend/apis/messages.py)

<details>
<summary><code>def cancel_message(account_id: UUID, message_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessResponse, CancelMessageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a scheduled message. Access requires `messages:cancel:all` or a
cancel role matching the message's sender domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.messages.with_raw_response.cancel_message(
    UUID("00000000-0000-0000-0000-000000000000"), "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelMessageErrorBody
```

**Async**

```python
result = await async_client.messages.with_raw_response.cancel_message(
    UUID("00000000-0000-0000-0000-000000000000"), "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelMessageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>message_id</code> | <code>str</code> | Message API ID. Accepts the generated Message-ID returned by [Create Message](https://ahasend.com/docs/api-reference/messages/create-message) or [Create Template Message](https://ahasend.com/docs/api-reference/messages/create-template-message), for example `<uuid@example.com>`, or the bare UUID portion. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SuccessResponse](ahasend/models/success_response.py), [CancelMessageErrorBody](ahasend/errors/cancel_message_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Scheduled message is cancelled

**On `Failure`**: `error` is <code>[CancelMessageErrorBody](ahasend/errors/cancel_message_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_conversation_message(account_id: UUID, body: CreateConversationMessageRequest | CreateConversationMessageRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateMessageResponse, CreateConversationMessageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates and sends a conversational message (with support for CC and BCC) to one or more recipients. This API does not support template substitutions, use Create Message instead if you need substitutions.

**Validation Requirements:**
- Either `text_content` or `html_content` is required
- `from.email` must be from a domain you own with valid DNS records
- `retention.metadata` must be between 1 and 30 days
- `retention.data` must be between 0 and 30 days
- If the `reply_to` parameter is provided, do not include `reply-to` in headers
- If the `cc` parameter is provided, do not include `cc` in headers
- `message-id` header will be ignored and automatically generated
- header names must be visible ASCII with no space and no colon; an empty name, or one holding a space, a colon or a line break, is rejected
- Schedule times must be in RFC3339 format
- `schedule.first_attempt` must be in the future and within 7 days of the request
- `schedule.expires` must be in the future and within 8 days of the request

Authorization uses the domain in `from.email`: either
`messages:send:all` or the matching domain-specific send role is
sufficient.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.messages.with_raw_response.create_conversation_message(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateConversationMessageRequest(
        from_=Address(email="user@example.com"), to=[Address(email="user@example.com")], subject="some example string"
    ),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMessageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConversationMessageErrorBody
```

**Async**

```python
result = await async_client.messages.with_raw_response.create_conversation_message(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateConversationMessageRequest(
        from_=Address(email="user@example.com"), to=[Address(email="user@example.com")], subject="some example string"
    ),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMessageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConversationMessageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>body</code> | <code>[CreateConversationMessageRequest](ahasend/models/create_conversation_message_request.py) \| [CreateConversationMessageRequestDict](ahasend/models/create_conversation_message_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[CreateMessageResponse](ahasend/models/create_message_response.py), [CreateConversationMessageErrorBody](ahasend/errors/create_conversation_message_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateMessageResponse](ahasend/models/create_message_response.py)</code> -- Message created successfully

**On `Failure`**: `error` is <code>[CreateConversationMessageErrorBody](ahasend/errors/create_conversation_message_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 422, 500, 503 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_message(account_id: UUID, body: CreateMessageRequest | CreateMessageRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateMessageResponse, CreateMessageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates and sends a message to one or more recipients. This API cannot be used if you want to send a conversational/P2P message and set CC or BCC. Use Create Conversation Message instead.

**Validation Requirements:**
- Either `text_content` or `html_content` is required
- `from.email` must be from a domain you own with valid DNS records
- `retention.metadata` must be between 1 and 30 days
- `retention.data` must be between 0 and 30 days
- If `reply_to` is provided, do not include `reply-to` in headers
- `message-id` header will be ignored and automatically generated
- Schedule times must be in RFC3339 format
- `schedule.first_attempt` must be in the future and within 7 days of the request
- `schedule.expires` must be in the future and within 8 days of the request

**Headers and subject:**
- Header names must be visible ASCII with no space and no colon. An empty name, or one holding a space, a colon or a line break, is rejected.
- A substitution value that a header uses must not contain a line break. Such a request is rejected, and the error names the recipient.
- A `{{ name }}` in a subject that carries an emoji or an accented character is replaced before the message is built, for each recipient whose message carries substitutions. Such a subject is rejected when it holds template syntax other than `{{ name }}`, when a substitution value holds `{{`, `{%` or `{#`, or when the subject and the values combine into template syntax. See `subject`.

Authorization uses the domain in `from.email`: either
`messages:send:all` or the matching domain-specific send role is
sufficient.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.messages.with_raw_response.create_message(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateMessageRequest(
        from_=Address(email="user@example.com"),
        recipients=[Recipient(email="user@example.com")],
        subject="some example string",
    ),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMessageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMessageErrorBody
```

**Async**

```python
result = await async_client.messages.with_raw_response.create_message(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateMessageRequest(
        from_=Address(email="user@example.com"),
        recipients=[Recipient(email="user@example.com")],
        subject="some example string",
    ),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMessageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMessageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>body</code> | <code>[CreateMessageRequest](ahasend/models/create_message_request.py) \| [CreateMessageRequestDict](ahasend/models/create_message_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[CreateMessageResponse](ahasend/models/create_message_response.py), [CreateMessageErrorBody](ahasend/errors/create_message_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateMessageResponse](ahasend/models/create_message_response.py)</code> -- Message created successfully

**On `Failure`**: `error` is <code>[CreateMessageErrorBody](ahasend/errors/create_message_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 422, 500, 503 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_template_message(account_id: UUID, body: CreateTemplateMessageRequest | CreateTemplateMessageRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateMessageResponse, CreateTemplateMessageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends a stored transactional template to one or more recipients. Each recipient gets a separate message. The template supplies the body. It also supplies the subject, the sender and the reply-to when the request does not give them. To send content that is not stored in a template, use Create Message. **The message:**
The message has the template's HTML body, with the template's preview text added, and the template's text body. It has no AMP part. The message records the template: the message's `template_id` (Get Message) is the ID of this template. **Variables:**
Values for the template's variables come only from each recipient's `substitutions`. Every recipient must give a value for each required variable of the template (see `variables` on Get Template). If a recipient does not, the request is rejected with a 400 that names each recipient and the variables it does not give, and no message is sent. A value for a name that the template does not use is accepted. To fill a `list` variable, send an array; the template's `variables` show the fields each element needs. Your `subject` and `headers` resolve from the same values. A `{{ name }}` that has no value becomes empty. **Reserved variables:**
The send supplies `email` for each recipient: the recipient's address. When the template's design uses `unsubscribe_url`, the send also supplies it: a link made for each recipient. The message then carries `List-Unsubscribe` with that link and `List-Unsubscribe-Post: List-Unsubscribe=One-Click`, so the unsubscribe button of a mail client works. That button suppresses the recipient for the sending domain at once. The link opens a confirmation page, and the suppression happens when the recipient confirms. A `List-Unsubscribe` or `List-Unsubscribe-Post` in your `headers` is dropped, in any letter case. When the design does not use `unsubscribe_url`, no link is made and your headers are sent as you give them. A recipient's own value for a reserved variable is replaced. **Fields that are not accepted:**
These fields at the top of the request are rejected with a 400. Any value except `null` is rejected, `""` and `{}` included. - `substitutions`: `substitutions go on each recipient, not at the top of the request`
- `text_content`, `html_content` and `amp_content`: ` is not accepted, the template supplies the body`, with the name of the field

A request with more than one of them gets the error for the first in this list. These fields are checked as soon as the request body is read, before the rest of the request. **Sender:**
- When the request has no `from`, the message is sent from the template's default sender. When the template has no default sender, the request is rejected with a 400 `from is required because the template has no default sender`. - A `from` given in the request is used even when the template has a default sender. It must have an `email`, and it is checked as on Create Message. - The sender, the request's or the template's, must be from a domain you own with valid DNS records. - When the request has no `reply_to` and no `reply-to` in `headers`, the template's reply-to is used. **Subject:**
The request's `subject` is used when it holds more than spaces. If not, the template's published subject is used. When neither has a subject, the request is rejected with a 400 `the template has no subject, publish one on the template page or pass subject`. **Headers and subject:**
- Header names must be visible ASCII with no space and no colon. An empty name, or one holding a space, a colon or a line break, is rejected. - A substitution value that a header uses must not contain a line break. Such a request is rejected, and the error names the recipient. - A `{{ name }}` in a subject that carries an emoji or an accented character is replaced before the message is built, on every send.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.messages.with_raw_response.create_template_message(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateTemplateMessageRequest(
        template_id=UUID("00000000-0000-0000-0000-000000000000"), recipients=[Recipient(email="user@example.com")]
    ),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMessageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTemplateMessageErrorBody
```

**Async**

```python
result = await async_client.messages.with_raw_response.create_template_message(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateTemplateMessageRequest(
        template_id=UUID("00000000-0000-0000-0000-000000000000"), recipients=[Recipient(email="user@example.com")]
    ),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMessageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTemplateMessageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>body</code> | <code>[CreateTemplateMessageRequest](ahasend/models/create_template_message_request.py) \| [CreateTemplateMessageRequestDict](ahasend/models/create_template_message_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[CreateMessageResponse](ahasend/models/create_message_response.py), [CreateTemplateMessageErrorBody](ahasend/errors/create_template_message_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateMessageResponse](ahasend/models/create_message_response.py)</code> -- Message created successfully

**On `Failure`**: `error` is <code>[CreateTemplateMessageErrorBody](ahasend/errors/create_template_message_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 422, 500, 503 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_message(account_id: UUID, message_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Message, GetMessageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the complete message by its ID, including raw content and parsed content structure.
Access requires `messages:read:all` or a read role matching the
message's sender domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.messages.with_raw_response.get_message(
    UUID("00000000-0000-0000-0000-000000000000"), "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Message
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMessageErrorBody
```

**Async**

```python
result = await async_client.messages.with_raw_response.get_message(
    UUID("00000000-0000-0000-0000-000000000000"), "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Message
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMessageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>message_id</code> | <code>str</code> | Message API ID. Accepts the generated Message-ID returned by [Create Message](https://ahasend.com/docs/api-reference/messages/create-message) or [Create Template Message](https://ahasend.com/docs/api-reference/messages/create-template-message), for example `<uuid@example.com>`, or the bare UUID portion. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Message](ahasend/models/message.py), [GetMessageErrorBody](ahasend/errors/get_message_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Message](ahasend/models/message.py)</code> -- Message details

**On `Failure`**: `error` is <code>[GetMessageErrorBody](ahasend/errors/get_message_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_messages(account_id: UUID, *, status: str | None = None, sender: EmailStr | None = None, recipient: EmailStr | None = None, subject: str | None = None, message_id_header: str | None = None, tags: str | None = None, from_time: RFC3339DateTime | None = None, to_time: RFC3339DateTime | None = None, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PaginatedMessagesResponse, GetMessagesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of message summaries for the account. Can be filtered by various parameters.

`messages:read:all` can read across the account. Domain-scoped keys see
only messages for domains authorized by their matching read roles.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.messages.with_raw_response.get_messages(
    UUID("00000000-0000-0000-0000-000000000000"),
    status="Bounced,Failed",
    tags="billing,urgent",
    from_time=datetime(2023, 12, 25, 10, 30, 0, tzinfo=timezone.utc),
    to_time=datetime(2023, 12, 26, 10, 30, 0, tzinfo=timezone.utc),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedMessagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMessagesErrorBody
```

**Async**

```python
result = await async_client.messages.with_raw_response.get_messages(
    UUID("00000000-0000-0000-0000-000000000000"),
    status="Bounced,Failed",
    tags="billing,urgent",
    from_time=datetime(2023, 12, 25, 10, 30, 0, tzinfo=timezone.utc),
    to_time=datetime(2023, 12, 26, 10, 30, 0, tzinfo=timezone.utc),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedMessagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMessagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>status</code> | <code>str \| None</code> | Filter by comma-separated list of message statuses. Allowed values are:<br>`Received`, `Delivered`, `Opened`, `Clicked`, `Deferred`, `Bounced`, `Failed`, `Suppressed`,<br>`Sandbox Delivered`, `Sandbox Deferred`, `Sandbox Failed`, `Sandbox Bounced`,<br>and `Sandbox Suppressed`.<br><br>Delivery and engagement statuses are cumulative: `Delivered` also matches messages<br>currently marked `Opened` or `Clicked`, and `Opened` also matches messages currently<br>marked `Clicked`.<br>**Default**: <code>None</code> |
| <code>sender</code> | <code>EmailStr \| None</code> | Sender email address (must be from domain in API key scopes)<br>**Default**: <code>None</code> |
| <code>recipient</code> | <code>EmailStr \| None</code> | Recipient email address<br>**Default**: <code>None</code> |
| <code>subject</code> | <code>str \| None</code> | Filter by subject text<br>**Default**: <code>None</code> |
| <code>message_id_header</code> | <code>str \| None</code> | Filter by message ID header (same ID returned by CreateMessage API)<br>**Default**: <code>None</code> |
| <code>tags</code> | <code>str \| None</code> | Filter by comma-separated list of tags (max 20)<br>**Default**: <code>None</code> |
| <code>from_time</code> | <code>RFC3339DateTime \| None</code> | Filter messages created after this time (RFC3339 format)<br>**Default**: <code>None</code> |
| <code>to_time</code> | <code>RFC3339DateTime \| None</code> | Filter messages created before this time (RFC3339 format)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return (1-100)<br>**Default**: <code>100</code> |
| <code>after</code> | <code>str \| None</code> | Pagination cursor for the next page. Provide the value provided in `next_cursor` from the response.<br>**Default**: <code>None</code> |
| <code>before</code> | <code>str \| None</code> | Pagination cursor for the previous page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[PaginatedMessagesResponse](ahasend/models/paginated_messages_response.py), [GetMessagesErrorBody](ahasend/errors/get_messages_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PaginatedMessagesResponse](ahasend/models/paginated_messages_response.py)</code> -- List of messages

**On `Failure`**: `error` is <code>[GetMessagesErrorBody](ahasend/errors/get_messages_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Routes

> Source: [Routes](ahasend/apis/routes.py)

<details>
<summary><code>def create_route(account_id: UUID, body: CreateRouteRequest | CreateRouteRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatedRoute, CreateRouteErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new route for inbound email routing. Authorization uses the
domain in `recipient`: the global write role or its matching
domain-specific write role is sufficient.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routes.with_raw_response.create_route(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateRouteRequest(name="some example string", url="https://example.com", recipient="some example string"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatedRoute
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRouteErrorBody
```

**Async**

```python
result = await async_client.routes.with_raw_response.create_route(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateRouteRequest(name="some example string", url="https://example.com", recipient="some example string"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatedRoute
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRouteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>body</code> | <code>[CreateRouteRequest](ahasend/models/create_route_request.py) \| [CreateRouteRequestDict](ahasend/models/create_route_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[CreatedRoute](ahasend/models/created_route.py), [CreateRouteErrorBody](ahasend/errors/create_route_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatedRoute](ahasend/models/created_route.py)</code> -- Route created successfully

**On `Failure`**: `error` is <code>[CreateRouteErrorBody](ahasend/errors/create_route_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 422, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_route(account_id: UUID, route_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessResponse, DeleteRouteErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a route. Access requires the global delete role or a delete role
matching the route's recipient domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routes.with_raw_response.delete_route(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRouteErrorBody
```

**Async**

```python
result = await async_client.routes.with_raw_response.delete_route(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRouteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>route_id</code> | <code>UUID</code> | Route ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SuccessResponse](ahasend/models/success_response.py), [DeleteRouteErrorBody](ahasend/errors/delete_route_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Route deleted successfully

**On `Failure`**: `error` is <code>[DeleteRouteErrorBody](ahasend/errors/delete_route_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_route(account_id: UUID, route_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Route, GetRouteErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a specific route by ID. Access requires the global read role or
a read role matching the route's recipient domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routes.with_raw_response.get_route(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Route
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRouteErrorBody
```

**Async**

```python
result = await async_client.routes.with_raw_response.get_route(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Route
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRouteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>route_id</code> | <code>UUID</code> | Route ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Route](ahasend/models/route.py), [GetRouteErrorBody](ahasend/errors/get_route_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Route](ahasend/models/route.py)</code> -- Route details

**On `Failure`**: `error` is <code>[GetRouteErrorBody](ahasend/errors/get_route_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_routes(account_id: UUID, *, domain: str | None = None, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PaginatedRoutesResponse, GetRoutesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of routes for the account. A domain-scoped key must
provide the matching `domain` query parameter; the global read role can
list without that filter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routes.with_raw_response.get_routes(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedRoutesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRoutesErrorBody
```

**Async**

```python
result = await async_client.routes.with_raw_response.get_routes(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedRoutesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRoutesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>domain</code> | <code>str \| None</code> | Domain to filter routes by. Required when using a domain-scoped routes:read:{domain} API key.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return (1-100)<br>**Default**: <code>100</code> |
| <code>after</code> | <code>str \| None</code> | Pagination cursor for the next page. Provide the value provided in `next_cursor` from the response.<br>**Default**: <code>None</code> |
| <code>before</code> | <code>str \| None</code> | Pagination cursor for the previous page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[PaginatedRoutesResponse](ahasend/models/paginated_routes_response.py), [GetRoutesErrorBody](ahasend/errors/get_routes_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PaginatedRoutesResponse](ahasend/models/paginated_routes_response.py)</code> -- List of routes

**On `Failure`**: `error` is <code>[GetRoutesErrorBody](ahasend/errors/get_routes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_route(account_id: UUID, route_id: UUID, body: UpdateRouteRequest | UpdateRouteRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Route, UpdateRouteErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing route. A domain-scoped key must authorize the
existing recipient domain and, when `recipient` changes, the new domain;
`routes:write:all` satisfies both checks.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routes.with_raw_response.update_route(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000"), UpdateRouteRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Route
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRouteErrorBody
```

**Async**

```python
result = await async_client.routes.with_raw_response.update_route(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000"), UpdateRouteRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Route
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRouteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>route_id</code> | <code>UUID</code> | Route ID |
| <code>body</code> | <code>[UpdateRouteRequest](ahasend/models/update_route_request.py) \| [UpdateRouteRequestDict](ahasend/models/update_route_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Route](ahasend/models/route.py), [UpdateRouteErrorBody](ahasend/errors/update_route_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Route](ahasend/models/route.py)</code> -- Route updated successfully

**On `Failure`**: `error` is <code>[UpdateRouteErrorBody](ahasend/errors/update_route_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SmtpCredentials

> Source: [SmtpCredentials](ahasend/apis/smtp_credentials.py)

<details>
<summary><code>def create_smtp_credential(account_id: UUID, body: CreateSmtpCredentialRequest | CreateSmtpCredentialRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatedSmtpCredential, CreateSmtpCredentialErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new SMTP credential for SMTP authentication. A `scoped`
credential requires at least one domain and the key must have write
permission for every supplied domain. A `global` credential requires
`smtp-credentials:write:all`; supplied domains are accepted but ignored,
and the response contains `domains: []`. SMTP credentials have no
update endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.smtp_credentials.with_raw_response.create_smtp_credential(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateSmtpCredentialRequest(name="some example string", scope=Scope.GLOBAL),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatedSmtpCredential
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSmtpCredentialErrorBody
```

**Async**

```python
result = await async_client.smtp_credentials.with_raw_response.create_smtp_credential(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateSmtpCredentialRequest(name="some example string", scope=Scope.GLOBAL),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatedSmtpCredential
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSmtpCredentialErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>body</code> | <code>[CreateSmtpCredentialRequest](ahasend/models/create_smtp_credential_request.py) \| [CreateSmtpCredentialRequestDict](ahasend/models/create_smtp_credential_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[CreatedSmtpCredential](ahasend/models/created_smtp_credential.py), [CreateSmtpCredentialErrorBody](ahasend/errors/create_smtp_credential_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatedSmtpCredential](ahasend/models/created_smtp_credential.py)</code> -- SMTP credential created successfully

**On `Failure`**: `error` is <code>[CreateSmtpCredentialErrorBody](ahasend/errors/create_smtp_credential_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 422, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_smtp_credential(account_id: UUID, smtp_credential_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessResponse, DeleteSmtpCredentialErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an SMTP credential. Access requires the global delete role or a
delete role matching at least one associated domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.smtp_credentials.with_raw_response.delete_smtp_credential(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSmtpCredentialErrorBody
```

**Async**

```python
result = await async_client.smtp_credentials.with_raw_response.delete_smtp_credential(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSmtpCredentialErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>smtp_credential_id</code> | <code>UUID</code> | SMTP Credential ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SuccessResponse](ahasend/models/success_response.py), [DeleteSmtpCredentialErrorBody](ahasend/errors/delete_smtp_credential_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- SMTP credential deleted successfully

**On `Failure`**: `error` is <code>[DeleteSmtpCredentialErrorBody](ahasend/errors/delete_smtp_credential_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_smtp_credential(account_id: UUID, smtp_credential_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SmtpCredential, GetSmtpCredentialErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a specific SMTP credential by ID. Access requires the global
read role or a read role matching at least one associated domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.smtp_credentials.with_raw_response.get_smtp_credential(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SmtpCredential
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSmtpCredentialErrorBody
```

**Async**

```python
result = await async_client.smtp_credentials.with_raw_response.get_smtp_credential(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SmtpCredential
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSmtpCredentialErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>smtp_credential_id</code> | <code>UUID</code> | SMTP Credential ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SmtpCredential](ahasend/models/smtp_credential.py), [GetSmtpCredentialErrorBody](ahasend/errors/get_smtp_credential_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SmtpCredential](ahasend/models/smtp_credential.py)</code> -- SMTP credential details

**On `Failure`**: `error` is <code>[GetSmtpCredentialErrorBody](ahasend/errors/get_smtp_credential_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_smtp_credentials(account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PaginatedSmtpCredentialsResponse, GetSmtpCredentialsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of SMTP credentials for the account. The global read role
sees all credentials; domain-scoped roles return credentials associated
with at least one authorized domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.smtp_credentials.with_raw_response.get_smtp_credentials(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedSmtpCredentialsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSmtpCredentialsErrorBody
```

**Async**

```python
result = await async_client.smtp_credentials.with_raw_response.get_smtp_credentials(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedSmtpCredentialsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSmtpCredentialsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return (1-100)<br>**Default**: <code>100</code> |
| <code>after</code> | <code>str \| None</code> | Pagination cursor for the next page. Provide the value provided in `next_cursor` from the response.<br>**Default**: <code>None</code> |
| <code>before</code> | <code>str \| None</code> | Pagination cursor for the previous page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[PaginatedSmtpCredentialsResponse](ahasend/models/paginated_smtp_credentials_response.py), [GetSmtpCredentialsErrorBody](ahasend/errors/get_smtp_credentials_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PaginatedSmtpCredentialsResponse](ahasend/models/paginated_smtp_credentials_response.py)</code> -- List of SMTP credentials

**On `Failure`**: `error` is <code>[GetSmtpCredentialsErrorBody](ahasend/errors/get_smtp_credentials_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Statistics

> Source: [Statistics](ahasend/apis/statistics.py)

<details>
<summary><code>def get_bounce_statistics(account_id: UUID, *, from_time: RFC3339DateTime | None = None, to_time: RFC3339DateTime | None = None, sender_domain: str | None = None, recipient_domains: str | None = None, tags: str | None = None, group_by: GroupByOrStr | None = GroupBy.DAY, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BounceStatisticsResponse, GetBounceStatisticsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns transactional bounce statistics grouped by classification

The global statistics role can query all sender domains. A
domain-scoped key is limited to authorized domains and must authorize
every comma-separated value supplied in `sender_domain`.

**Query Parameters:**
- `from_time`: Filter statistics after this date (RFC3339 format)
- `to_time`: Filter statistics before this date (RFC3339 format)
- `sender_domain`: Filter by sender domain
- `recipient_domains`: Filter by recipient domain
- `tags`: Filter by tags (comma-separated)
- `group_by`: Group by time period (hour, day, week, month)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.statistics.with_raw_response.get_bounce_statistics(
    UUID("00000000-0000-0000-0000-000000000000"), recipient_domains="gmail.com,googlemail.com"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BounceStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBounceStatisticsErrorBody
```

**Async**

```python
result = await async_client.statistics.with_raw_response.get_bounce_statistics(
    UUID("00000000-0000-0000-0000-000000000000"), recipient_domains="gmail.com,googlemail.com"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BounceStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBounceStatisticsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>from_time</code> | <code>RFC3339DateTime \| None</code> | Filter statistics after this datetime (RFC3339 format)<br>**Default**: <code>None</code> |
| <code>to_time</code> | <code>RFC3339DateTime \| None</code> | Filter statistics before this datetime (RFC3339 format)<br>**Default**: <code>None</code> |
| <code>sender_domain</code> | <code>str \| None</code> | Comma-separated sender domains; the key must authorize every requested domain<br>**Default**: <code>None</code> |
| <code>recipient_domains</code> | <code>str \| None</code> | Filter by a comma separated list of recipient domains<br>**Default**: <code>None</code> |
| <code>tags</code> | <code>str \| None</code> | Filter by tags (comma-separated)<br>**Default**: <code>None</code> |
| <code>group_by</code> | <code>[GroupByOrStr](ahasend/models/enums/group_by.py) \| None</code> | Group by time period<br>**Default**: <code>GroupBy.DAY</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[BounceStatisticsResponse](ahasend/models/bounce_statistics_response.py), [GetBounceStatisticsErrorBody](ahasend/errors/get_bounce_statistics_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BounceStatisticsResponse](ahasend/models/bounce_statistics_response.py)</code> -- Bounce statistics

**On `Failure`**: `error` is <code>[GetBounceStatisticsErrorBody](ahasend/errors/get_bounce_statistics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_deliverability_statistics(account_id: UUID, *, from_time: RFC3339DateTime | None = None, to_time: RFC3339DateTime | None = None, sender_domain: str | None = None, recipient_domains: str | None = None, tags: str | None = None, group_by: GroupByOrStr | None = GroupBy.DAY, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeliverabilityStatisticsResponse, GetDeliverabilityStatisticsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns transactional deliverability statistics grouped by status

The global statistics role can query all sender domains. A
domain-scoped key is limited to authorized domains and must authorize
every comma-separated value supplied in `sender_domain`.

**Query Parameters:**
- `from_time`: Filter statistics after this date (RFC3339 format)
- `to_time`: Filter statistics before this date (RFC3339 format)
- `sender_domain`: Filter by sender domain
- `recipient_domains`: Filter by recipient domain
- `tags`: Filter by tags (comma-separated)
- `group_by`: Group by time period (hour, day, week, month)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.statistics.with_raw_response.get_deliverability_statistics(
    UUID("00000000-0000-0000-0000-000000000000"), recipient_domains="gmail.com,googlemail.com"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeliverabilityStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeliverabilityStatisticsErrorBody
```

**Async**

```python
result = await async_client.statistics.with_raw_response.get_deliverability_statistics(
    UUID("00000000-0000-0000-0000-000000000000"), recipient_domains="gmail.com,googlemail.com"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeliverabilityStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeliverabilityStatisticsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>from_time</code> | <code>RFC3339DateTime \| None</code> | Filter statistics after this datetime (RFC3339 format)<br>**Default**: <code>None</code> |
| <code>to_time</code> | <code>RFC3339DateTime \| None</code> | Filter statistics before this datetime (RFC3339 format)<br>**Default**: <code>None</code> |
| <code>sender_domain</code> | <code>str \| None</code> | Comma-separated sender domains; the key must authorize every requested domain<br>**Default**: <code>None</code> |
| <code>recipient_domains</code> | <code>str \| None</code> | Filter by a comma separated list of recipient domains<br>**Default**: <code>None</code> |
| <code>tags</code> | <code>str \| None</code> | Filter by tags (comma-separated)<br>**Default**: <code>None</code> |
| <code>group_by</code> | <code>[GroupByOrStr](ahasend/models/enums/group_by.py) \| None</code> | Group by time period<br>**Default**: <code>GroupBy.DAY</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[DeliverabilityStatisticsResponse](ahasend/models/deliverability_statistics_response.py), [GetDeliverabilityStatisticsErrorBody](ahasend/errors/get_deliverability_statistics_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeliverabilityStatisticsResponse](ahasend/models/deliverability_statistics_response.py)</code> -- Deliverability statistics

**On `Failure`**: `error` is <code>[GetDeliverabilityStatisticsErrorBody](ahasend/errors/get_deliverability_statistics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_delivery_time_statistics(account_id: UUID, *, from_time: RFC3339DateTime | None = None, to_time: RFC3339DateTime | None = None, sender_domain: str | None = None, recipient_domains: str | None = None, tags: str | None = None, group_by: GroupByOrStr | None = GroupBy.DAY, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeliveryTimeStatisticsResponse, GetDeliveryTimeStatisticsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns transactional delivery time statistics grouped by recipient domain

The global statistics role can query all sender domains. A
domain-scoped key is limited to authorized domains and must authorize
every comma-separated value supplied in `sender_domain`.

**Query Parameters:**
- `from_time`: Filter statistics after this date (RFC3339 format)
- `to_time`: Filter statistics before this date (RFC3339 format)
- `sender_domain`: Filter by sender domain
- `recipient_domains`: Filter by recipient domains
- `tags`: Filter by tags (comma-separated)
- `group_by`: Group by time period (hour, day, week, month)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.statistics.with_raw_response.get_delivery_time_statistics(
    UUID("00000000-0000-0000-0000-000000000000"), recipient_domains="gmail.com,googlemail.com"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeliveryTimeStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeliveryTimeStatisticsErrorBody
```

**Async**

```python
result = await async_client.statistics.with_raw_response.get_delivery_time_statistics(
    UUID("00000000-0000-0000-0000-000000000000"), recipient_domains="gmail.com,googlemail.com"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeliveryTimeStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeliveryTimeStatisticsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>from_time</code> | <code>RFC3339DateTime \| None</code> | Filter statistics after this datetime (RFC3339 format)<br>**Default**: <code>None</code> |
| <code>to_time</code> | <code>RFC3339DateTime \| None</code> | Filter statistics before this datetime (RFC3339 format)<br>**Default**: <code>None</code> |
| <code>sender_domain</code> | <code>str \| None</code> | Comma-separated sender domains; the key must authorize every requested domain<br>**Default**: <code>None</code> |
| <code>recipient_domains</code> | <code>str \| None</code> | Filter by a comma separated list of recipient domains<br>**Default**: <code>None</code> |
| <code>tags</code> | <code>str \| None</code> | Filter by tags (comma-separated)<br>**Default**: <code>None</code> |
| <code>group_by</code> | <code>[GroupByOrStr](ahasend/models/enums/group_by.py) \| None</code> | Group by time period<br>**Default**: <code>GroupBy.DAY</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[DeliveryTimeStatisticsResponse](ahasend/models/delivery_time_statistics_response.py), [GetDeliveryTimeStatisticsErrorBody](ahasend/errors/get_delivery_time_statistics_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeliveryTimeStatisticsResponse](ahasend/models/delivery_time_statistics_response.py)</code> -- Delivery time statistics

**On `Failure`**: `error` is <code>[GetDeliveryTimeStatisticsErrorBody](ahasend/errors/get_delivery_time_statistics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Subaccounts

> Source: [Subaccounts](ahasend/apis/subaccounts.py)

<details>
<summary><code>def create_sub_account(account_id: UUID, body: CreateSubAccountRequest | CreateSubAccountRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SubAccount, CreateSubAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new sub account under the parent account

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subaccounts.with_raw_response.create_sub_account(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateSubAccountRequest(name="some example string", website="some example string"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubAccount
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSubAccountErrorBody
```

**Async**

```python
result = await async_client.subaccounts.with_raw_response.create_sub_account(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateSubAccountRequest(name="some example string", website="some example string"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubAccount
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSubAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Parent account ID |
| <code>body</code> | <code>[CreateSubAccountRequest](ahasend/models/create_sub_account_request.py) \| [CreateSubAccountRequestDict](ahasend/models/create_sub_account_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SubAccount](ahasend/models/sub_account.py), [CreateSubAccountErrorBody](ahasend/errors/create_sub_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SubAccount](ahasend/models/sub_account.py)</code> -- Sub account created successfully

**On `Failure`**: `error` is <code>[CreateSubAccountErrorBody](ahasend/errors/create_sub_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 422, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_sub_account_api_key(account_id: UUID, sub_account_id: UUID, body: CreateApiKeyRequest | CreateApiKeyRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[V2AccountsSubAccountsApiKeysResponse, CreateSubAccountApiKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an API key owned by the sub account. Parent credentials must belong to the parent account and include `sub-account-api-keys:write`; sub-account credentials cannot manage nested API keys. The returned `secret_key` authenticates as the child account and should be stored immediately.

Bootstrap example:
1. Create the sub account with `POST /v2/accounts/{account_id}/sub-accounts` and a unique `Idempotency-Key`.
2. Create the bootstrap child API key with this endpoint and a different unique `Idempotency-Key`.
3. Store the one-time `secret_key` from the `201` response. Exact idempotent replays within 5 minutes return the same `secret_key`.
4. Use that child secret with the child `sub_account_id` as the `account_id` on ordinary v2 routes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subaccounts.with_raw_response.create_sub_account_api_key(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateApiKeyRequest(label="Bootstrap key", scopes=["messages:send:all", "domains:read"]),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V2AccountsSubAccountsApiKeysResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSubAccountApiKeyErrorBody
```

**Async**

```python
result = await async_client.subaccounts.with_raw_response.create_sub_account_api_key(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateApiKeyRequest(label="Bootstrap key", scopes=["messages:send:all", "domains:read"]),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V2AccountsSubAccountsApiKeysResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSubAccountApiKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Parent account ID |
| <code>sub_account_id</code> | <code>UUID</code> | Sub account ID |
| <code>body</code> | <code>[CreateApiKeyRequest](ahasend/models/create_api_key_request.py) \| [CreateApiKeyRequestDict](ahasend/models/create_api_key_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[V2AccountsSubAccountsApiKeysResponse](ahasend/models/v2_accounts_sub_accounts_api_keys_response.py), [CreateSubAccountApiKeyErrorBody](ahasend/errors/create_sub_account_api_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[V2AccountsSubAccountsApiKeysResponse](ahasend/models/v2_accounts_sub_accounts_api_keys_response.py)</code> -- Sub-account API key created successfully

**On `Failure`**: `error` is <code>[CreateSubAccountApiKeyErrorBody](ahasend/errors/create_sub_account_api_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 422, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_sub_account(account_id: UUID, sub_account_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessResponse, DeleteSubAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Soft-deletes a sub account under the parent account

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subaccounts.with_raw_response.delete_sub_account(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSubAccountErrorBody
```

**Async**

```python
result = await async_client.subaccounts.with_raw_response.delete_sub_account(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSubAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Parent account ID |
| <code>sub_account_id</code> | <code>UUID</code> | Sub account ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SuccessResponse](ahasend/models/success_response.py), [DeleteSubAccountErrorBody](ahasend/errors/delete_sub_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Sub account deleted successfully

**On `Failure`**: `error` is <code>[DeleteSubAccountErrorBody](ahasend/errors/delete_sub_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_sub_account_api_key(account_id: UUID, sub_account_id: UUID, key_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessResponse, DeleteSubAccountApiKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an API key owned by a sub account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subaccounts.with_raw_response.delete_sub_account_api_key(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSubAccountApiKeyErrorBody
```

**Async**

```python
result = await async_client.subaccounts.with_raw_response.delete_sub_account_api_key(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSubAccountApiKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Parent account ID |
| <code>sub_account_id</code> | <code>UUID</code> | Sub account ID |
| <code>key_id</code> | <code>UUID</code> | API key ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SuccessResponse](ahasend/models/success_response.py), [DeleteSubAccountApiKeyErrorBody](ahasend/errors/delete_sub_account_api_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Sub-account API key deleted successfully

**On `Failure`**: `error` is <code>[DeleteSubAccountApiKeyErrorBody](ahasend/errors/delete_sub_account_api_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_sub_account(account_id: UUID, sub_account_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SubAccount, GetSubAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a specific sub account under the parent account

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subaccounts.with_raw_response.get_sub_account(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubAccount
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubAccountErrorBody
```

**Async**

```python
result = await async_client.subaccounts.with_raw_response.get_sub_account(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubAccount
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Parent account ID |
| <code>sub_account_id</code> | <code>UUID</code> | Sub account ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SubAccount](ahasend/models/sub_account.py), [GetSubAccountErrorBody](ahasend/errors/get_sub_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SubAccount](ahasend/models/sub_account.py)</code> -- Sub account details

**On `Failure`**: `error` is <code>[GetSubAccountErrorBody](ahasend/errors/get_sub_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_sub_account_api_key(account_id: UUID, sub_account_id: UUID, key_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiKey, GetSubAccountApiKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a specific API key owned by a sub account. The `secret_key` field is omitted from read responses.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subaccounts.with_raw_response.get_sub_account_api_key(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiKey
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubAccountApiKeyErrorBody
```

**Async**

```python
result = await async_client.subaccounts.with_raw_response.get_sub_account_api_key(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiKey
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubAccountApiKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Parent account ID |
| <code>sub_account_id</code> | <code>UUID</code> | Sub account ID |
| <code>key_id</code> | <code>UUID</code> | API key ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[ApiKey](ahasend/models/api_key.py), [GetSubAccountApiKeyErrorBody](ahasend/errors/get_sub_account_api_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiKey](ahasend/models/api_key.py)</code> -- Sub-account API key details

**On `Failure`**: `error` is <code>[GetSubAccountApiKeyErrorBody](ahasend/errors/get_sub_account_api_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_sub_accounts_usage(account_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SubAccountUsageResponse, GetSubAccountsUsageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns current billing-period usage and proportional allocated cost for the parent and active sub accounts

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subaccounts.with_raw_response.get_sub_accounts_usage(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubAccountUsageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubAccountsUsageErrorBody
```

**Async**

```python
result = await async_client.subaccounts.with_raw_response.get_sub_accounts_usage(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubAccountUsageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubAccountsUsageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Parent account ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SubAccountUsageResponse](ahasend/models/sub_account_usage_response.py), [GetSubAccountsUsageErrorBody](ahasend/errors/get_sub_accounts_usage_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SubAccountUsageResponse](ahasend/models/sub_account_usage_response.py)</code> -- Sub-account usage breakdown

**On `Failure`**: `error` is <code>[GetSubAccountsUsageErrorBody](ahasend/errors/get_sub_accounts_usage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_sub_account_api_keys(account_id: UUID, sub_account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PaginatedApiKeysResponse, ListSubAccountApiKeysErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a cursor-paginated list of API keys owned by a sub account. The `secret_key` field is omitted from list responses.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subaccounts.with_raw_response.list_sub_account_api_keys(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedApiKeysResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubAccountApiKeysErrorBody
```

**Async**

```python
result = await async_client.subaccounts.with_raw_response.list_sub_account_api_keys(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedApiKeysResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubAccountApiKeysErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Parent account ID |
| <code>sub_account_id</code> | <code>UUID</code> | Sub account ID |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return (1-100)<br>**Default**: <code>100</code> |
| <code>after</code> | <code>str \| None</code> | Pagination cursor for the next page. Provide the value from `next_cursor` in the response.<br>**Default**: <code>None</code> |
| <code>before</code> | <code>str \| None</code> | Pagination cursor for the previous page. Provide the value from `previous_cursor` in the response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[PaginatedApiKeysResponse](ahasend/models/paginated_api_keys_response.py), [ListSubAccountApiKeysErrorBody](ahasend/errors/list_sub_account_api_keys_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PaginatedApiKeysResponse](ahasend/models/paginated_api_keys_response.py)</code> -- List of sub-account API keys

**On `Failure`**: `error` is <code>[ListSubAccountApiKeysErrorBody](ahasend/errors/list_sub_account_api_keys_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_sub_accounts(account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PaginatedSubAccountsResponse, ListSubAccountsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a cursor-paginated list of sub accounts under the parent account. Soft-deleted sub accounts are not included; usage billed for sub accounts deleted during the current period is reported by the usage endpoint's `removed_sub_accounts` aggregate.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subaccounts.with_raw_response.list_sub_accounts(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedSubAccountsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubAccountsErrorBody
```

**Async**

```python
result = await async_client.subaccounts.with_raw_response.list_sub_accounts(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedSubAccountsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubAccountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Parent account ID |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return (1-100)<br>**Default**: <code>100</code> |
| <code>after</code> | <code>str \| None</code> | Pagination cursor for the next page. Provide the value from `next_cursor` in the response.<br>**Default**: <code>None</code> |
| <code>before</code> | <code>str \| None</code> | Pagination cursor for the previous page. Provide the value from `previous_cursor` in the response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[PaginatedSubAccountsResponse](ahasend/models/paginated_sub_accounts_response.py), [ListSubAccountsErrorBody](ahasend/errors/list_sub_accounts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PaginatedSubAccountsResponse](ahasend/models/paginated_sub_accounts_response.py)</code> -- List of sub accounts

**On `Failure`**: `error` is <code>[ListSubAccountsErrorBody](ahasend/errors/list_sub_accounts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def suspend_sub_account(account_id: UUID, sub_account_id: UUID, body: SuspendSubAccountRequest | SuspendSubAccountRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SubAccount, SuspendSubAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Pauses sending on a sub account under the parent account. The status of the sub account becomes `suspended`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subaccounts.with_raw_response.suspend_sub_account(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    SuspendSubAccountRequest(reason="some example string"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubAccount
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SuspendSubAccountErrorBody
```

**Async**

```python
result = await async_client.subaccounts.with_raw_response.suspend_sub_account(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    SuspendSubAccountRequest(reason="some example string"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubAccount
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SuspendSubAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Parent account ID |
| <code>sub_account_id</code> | <code>UUID</code> | Sub account ID |
| <code>body</code> | <code>[SuspendSubAccountRequest](ahasend/models/suspend_sub_account_request.py) \| [SuspendSubAccountRequestDict](ahasend/models/suspend_sub_account_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SubAccount](ahasend/models/sub_account.py), [SuspendSubAccountErrorBody](ahasend/errors/suspend_sub_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SubAccount](ahasend/models/sub_account.py)</code> -- Sub account paused successfully

**On `Failure`**: `error` is <code>[SuspendSubAccountErrorBody](ahasend/errors/suspend_sub_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def unpause_sub_account_domain(account_id: UUID, sub_account_id: UUID, domain: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Domain, UnpauseSubAccountDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lifts the pause on a domain of a sub account under the parent account, so that the domain can send again.
The call is idempotent: if sending from the domain is not paused, it changes nothing and returns the domain.
A change of the pause can take some minutes to apply to new email.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subaccounts.with_raw_response.unpause_sub_account_domain(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000"), "example.com"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Domain
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnpauseSubAccountDomainErrorBody
```

**Async**

```python
result = await async_client.subaccounts.with_raw_response.unpause_sub_account_domain(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000"), "example.com"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Domain
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnpauseSubAccountDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Parent account ID |
| <code>sub_account_id</code> | <code>UUID</code> | Sub account ID |
| <code>domain</code> | <code>str</code> | Domain name |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Domain](ahasend/models/domain.py), [UnpauseSubAccountDomainErrorBody](ahasend/errors/unpause_sub_account_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Domain](ahasend/models/domain.py)</code> -- The domain, with sending not paused

**On `Failure`**: `error` is <code>[UnpauseSubAccountDomainErrorBody](ahasend/errors/unpause_sub_account_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def unsuspend_sub_account(account_id: UUID, sub_account_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SubAccount, UnsuspendSubAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Resumes sending on a paused sub account under the parent account

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subaccounts.with_raw_response.unsuspend_sub_account(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubAccount
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnsuspendSubAccountErrorBody
```

**Async**

```python
result = await async_client.subaccounts.with_raw_response.unsuspend_sub_account(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubAccount
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnsuspendSubAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Parent account ID |
| <code>sub_account_id</code> | <code>UUID</code> | Sub account ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SubAccount](ahasend/models/sub_account.py), [UnsuspendSubAccountErrorBody](ahasend/errors/unsuspend_sub_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SubAccount](ahasend/models/sub_account.py)</code> -- Sub account resumed successfully

**On `Failure`**: `error` is <code>[UnsuspendSubAccountErrorBody](ahasend/errors/unsuspend_sub_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_sub_account(account_id: UUID, sub_account_id: UUID, body: UpdateSubAccountRequestUpdateSubAccountAnyOf | UpdateSubAccountRequestUpdateSubAccountAnyOfDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SubAccount, UpdateSubAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a sub account's editable settings

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subaccounts.with_raw_response.update_sub_account(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UpdateSubAccountRequest(name="some example string"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubAccount
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSubAccountErrorBody
```

**Async**

```python
result = await async_client.subaccounts.with_raw_response.update_sub_account(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UpdateSubAccountRequest(name="some example string"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubAccount
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSubAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Parent account ID |
| <code>sub_account_id</code> | <code>UUID</code> | Sub account ID |
| <code>body</code> | <code>[UpdateSubAccountRequestUpdateSubAccountAnyOf](ahasend/models/unions/update_sub_account_request_update_sub_account_any_of.py) \| [UpdateSubAccountRequestUpdateSubAccountAnyOfDict](ahasend/models/unions/update_sub_account_request_update_sub_account_any_of.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SubAccount](ahasend/models/sub_account.py), [UpdateSubAccountErrorBody](ahasend/errors/update_sub_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SubAccount](ahasend/models/sub_account.py)</code> -- Sub account updated successfully

**On `Failure`**: `error` is <code>[UpdateSubAccountErrorBody](ahasend/errors/update_sub_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_sub_account_api_key(account_id: UUID, sub_account_id: UUID, key_id: UUID, body: UpdateApiKeyRequestUpdateApiKeyAnyOf | UpdateApiKeyRequestUpdateApiKeyAnyOfDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiKey, UpdateSubAccountApiKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the label and scopes for an API key owned by a sub account. Updated scopes are validated against the child account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subaccounts.with_raw_response.update_sub_account_api_key(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UpdateApiKeyRequest(label="Updated bootstrap key"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiKey
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSubAccountApiKeyErrorBody
```

**Async**

```python
result = await async_client.subaccounts.with_raw_response.update_sub_account_api_key(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UpdateApiKeyRequest(label="Updated bootstrap key"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiKey
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSubAccountApiKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Parent account ID |
| <code>sub_account_id</code> | <code>UUID</code> | Sub account ID |
| <code>key_id</code> | <code>UUID</code> | API key ID |
| <code>body</code> | <code>[UpdateApiKeyRequestUpdateApiKeyAnyOf](ahasend/models/unions/update_api_key_request_update_api_key_any_of.py) \| [UpdateApiKeyRequestUpdateApiKeyAnyOfDict](ahasend/models/unions/update_api_key_request_update_api_key_any_of.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[ApiKey](ahasend/models/api_key.py), [UpdateSubAccountApiKeyErrorBody](ahasend/errors/update_sub_account_api_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiKey](ahasend/models/api_key.py)</code> -- Sub-account API key updated successfully

**On `Failure`**: `error` is <code>[UpdateSubAccountApiKeyErrorBody](ahasend/errors/update_sub_account_api_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Suppressions

> Source: [Suppressions](ahasend/apis/suppressions.py)

<details>
<summary><code>def create_suppression(account_id: UUID, body: CreateSuppressionRequest | CreateSuppressionRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateSuppressionResponse, CreateSuppressionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new suppression for an email address

**Validation Requirements:**
- `email` must be a valid email address
- `expires_at` must be in RFC3339 format
- `domain` is optional - if not provided, applies to all account domains

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.suppressions.with_raw_response.create_suppression(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateSuppressionRequest(email="user@example.com", expires_at=datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc)),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSuppressionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSuppressionErrorBody
```

**Async**

```python
result = await async_client.suppressions.with_raw_response.create_suppression(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateSuppressionRequest(email="user@example.com", expires_at=datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc)),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSuppressionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSuppressionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>body</code> | <code>[CreateSuppressionRequest](ahasend/models/create_suppression_request.py) \| [CreateSuppressionRequestDict](ahasend/models/create_suppression_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[CreateSuppressionResponse](ahasend/models/create_suppression_response.py), [CreateSuppressionErrorBody](ahasend/errors/create_suppression_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateSuppressionResponse](ahasend/models/create_suppression_response.py)</code> -- Suppression created successfully

**On `Failure`**: `error` is <code>[CreateSuppressionErrorBody](ahasend/errors/create_suppression_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 422, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_all_suppressions(account_id: UUID, *, domain: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessResponse, DeleteAllSuppressionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the account's suppressions, except protected ones. A suppression is
protected when the recipient made the decision themselves, by unsubscribing or by
reporting the message as spam; those are kept. The response message reports how
many were kept when any were.

**Query Parameters:**
- `domain`: Optional domain filter to delete suppressions for specific domain only

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.suppressions.with_raw_response.delete_all_suppressions(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAllSuppressionsErrorBody
```

**Async**

```python
result = await async_client.suppressions.with_raw_response.delete_all_suppressions(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAllSuppressionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>domain</code> | <code>str \| None</code> | Optional domain filter<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SuccessResponse](ahasend/models/success_response.py), [DeleteAllSuppressionsErrorBody](ahasend/errors/delete_all_suppressions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Suppressions deleted successfully, protected ones kept

**On `Failure`**: `error` is <code>[DeleteAllSuppressionsErrorBody](ahasend/errors/delete_all_suppressions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_suppression(account_id: UUID, email: EmailStr, *, domain: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessResponse, DeleteSuppressionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes suppressions for an email address

**Query Parameters:**
- `email`: Required email address to delete from suppression list
- `domain`: Optional domain filter to delete suppressions for specific domain only

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.suppressions.with_raw_response.delete_suppression(
    UUID("00000000-0000-0000-0000-000000000000"), "user@example.com"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSuppressionErrorBody
```

**Async**

```python
result = await async_client.suppressions.with_raw_response.delete_suppression(
    UUID("00000000-0000-0000-0000-000000000000"), "user@example.com"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSuppressionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>email</code> | <code>EmailStr</code> | Email address |
| <code>domain</code> | <code>str \| None</code> | Optional domain filter<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SuccessResponse](ahasend/models/success_response.py), [DeleteSuppressionErrorBody](ahasend/errors/delete_suppression_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Suppression deleted successfully

**On `Failure`**: `error` is <code>[DeleteSuppressionErrorBody](ahasend/errors/delete_suppression_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_suppressions(account_id: UUID, *, domain: str | None = None, email: EmailStr | None = None, from_time: RFC3339DateTime | None = None, to_time: RFC3339DateTime | None = None, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PaginatedSuppressionsResponse, GetSuppressionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of suppressions for the account

**Query Parameters:**
- `domain`: Filter by domain (optional)
- `email`: Filter by email (optional)
- `from_time`: Filter suppressions created after this time (RFC3339 format, optional)
- `to_time`: Filter suppressions created before this time (RFC3339 format, optional)
- `limit`: Maximum number of items to return (1-100, default: 100)
- `after`: Pagination cursor for the next page
- `before`: Pagination cursor for the previous page

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.suppressions.with_raw_response.get_suppressions(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedSuppressionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSuppressionsErrorBody
```

**Async**

```python
result = await async_client.suppressions.with_raw_response.get_suppressions(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedSuppressionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSuppressionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>domain</code> | <code>str \| None</code> | Filter by domain<br>**Default**: <code>None</code> |
| <code>email</code> | <code>EmailStr \| None</code> | Email address<br>**Default**: <code>None</code> |
| <code>from_time</code> | <code>RFC3339DateTime \| None</code> | Filter suppressions created after this time (RFC3339 format)<br>**Default**: <code>None</code> |
| <code>to_time</code> | <code>RFC3339DateTime \| None</code> | Filter suppressions created before this time (RFC3339 format)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return (1-100)<br>**Default**: <code>100</code> |
| <code>after</code> | <code>str \| None</code> | Pagination cursor for the next page. Provide the value provided in `next_cursor` from the response.<br>**Default**: <code>None</code> |
| <code>before</code> | <code>str \| None</code> | Pagination cursor for the previous page. Provide the value provided in `previous_cursor` from the response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[PaginatedSuppressionsResponse](ahasend/models/paginated_suppressions_response.py), [GetSuppressionsErrorBody](ahasend/errors/get_suppressions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PaginatedSuppressionsResponse](ahasend/models/paginated_suppressions_response.py)</code> -- List of suppressions

**On `Failure`**: `error` is <code>[GetSuppressionsErrorBody](ahasend/errors/get_suppressions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Templates

> Source: [Templates](ahasend/apis/templates.py)

<details>
<summary><code>def create_template(account_id: UUID, body: CreateTemplateRequest | CreateTemplateRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Template, CreateTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a transactional template. Its fields go to its draft, as a
dashboard save does, so sends keep failing until it is published: pass
`publish: true` to publish it in the same request, or call Publish
Template.

`content.mjml` makes an `advanced` template and `content.html` an `html`
template. A template with neither must name its `editor`. The editor never
changes after create.

MJML is compiled in strict mode, and HTML must use full `https://` URLs
for its images and stylesheets: the API cannot upload files.

A create with `publish: true` and nothing to publish is refused and
creates nothing.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.templates.with_raw_response.create_template(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateTemplateRequest(name="some example string"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Template
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTemplateErrorBody
```

**Async**

```python
result = await async_client.templates.with_raw_response.create_template(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateTemplateRequest(name="some example string"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Template
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>body</code> | <code>[CreateTemplateRequest](ahasend/models/create_template_request.py) \| [CreateTemplateRequestDict](ahasend/models/create_template_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Template](ahasend/models/template.py), [CreateTemplateErrorBody](ahasend/errors/create_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Template](ahasend/models/template.py)</code> -- Template created. The Template object is the published copy; `has_draft` says whether the request left a draft.

**On `Failure`**: `error` is <code>[CreateTemplateErrorBody](ahasend/errors/create_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 422, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_template(account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessResponse, DeleteTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a transactional template, as the dashboard does. Sends of it fail
from then on, and a second delete answers 404.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.templates.with_raw_response.delete_template(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTemplateErrorBody
```

**Async**

```python
result = await async_client.templates.with_raw_response.delete_template(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>template_id</code> | <code>UUID</code> | Template ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SuccessResponse](ahasend/models/success_response.py), [DeleteTemplateErrorBody](ahasend/errors/delete_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Template deleted

**On `Failure`**: `error` is <code>[DeleteTemplateErrorBody](ahasend/errors/delete_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def discard_template_draft(account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Template, DiscardTemplateDraftErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Discards a template's draft, the changes saved in the dashboard or through
the API that are not published yet. A template with no draft is answered
as it is, so the request can be repeated safely.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.templates.with_raw_response.discard_template_draft(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Template
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DiscardTemplateDraftErrorBody
```

**Async**

```python
result = await async_client.templates.with_raw_response.discard_template_draft(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Template
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DiscardTemplateDraftErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>template_id</code> | <code>UUID</code> | Template ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Template](ahasend/models/template.py), [DiscardTemplateDraftErrorBody](ahasend/errors/discard_template_draft_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Template](ahasend/models/template.py)</code> -- The template, with `has_draft` false

**On `Failure`**: `error` is <code>[DiscardTemplateDraftErrorBody](ahasend/errors/discard_template_draft_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 500, 503 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_template(account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Template, GetTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns one of the account's transactional templates: its published
copy, which is what a send uses, with its content and the variable list
a send has to satisfy. `has_draft` says whether changes are waiting to
be published; Get Template Draft returns them. A campaign design's ID
is not addressable here and answers 404.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.templates.with_raw_response.get_template(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Template
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTemplateErrorBody
```

**Async**

```python
result = await async_client.templates.with_raw_response.get_template(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Template
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>template_id</code> | <code>UUID</code> | Template ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Template](ahasend/models/template.py), [GetTemplateErrorBody](ahasend/errors/get_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Template](ahasend/models/template.py)</code> -- Template

**On `Failure`**: `error` is <code>[GetTemplateErrorBody](ahasend/errors/get_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_template_draft(account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TemplateDraft, GetTemplateDraftErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a template's draft: the changes saved in the dashboard or
through the API that are not published yet. Sends use the published
copy, which Get Template returns, until the draft is published.

A template with no draft answers 404 `template has no draft`; its
`has_draft` is false.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.templates.with_raw_response.get_template_draft(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TemplateDraft
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTemplateDraftErrorBody
```

**Async**

```python
result = await async_client.templates.with_raw_response.get_template_draft(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TemplateDraft
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTemplateDraftErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>template_id</code> | <code>UUID</code> | Template ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[TemplateDraft](ahasend/models/template_draft.py), [GetTemplateDraftErrorBody](ahasend/errors/get_template_draft_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TemplateDraft](ahasend/models/template_draft.py)</code> -- Template draft

**On `Failure`**: `error` is <code>[GetTemplateDraftErrorBody](ahasend/errors/get_template_draft_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_template_version(account_id: UUID, template_id: UUID, version_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TemplateVersionDetail, GetTemplateVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns one published version of a template with its content.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.templates.with_raw_response.get_template_version(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TemplateVersionDetail
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTemplateVersionErrorBody
```

**Async**

```python
result = await async_client.templates.with_raw_response.get_template_version(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TemplateVersionDetail
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTemplateVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>template_id</code> | <code>UUID</code> | Template ID |
| <code>version_id</code> | <code>UUID</code> | Version ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[TemplateVersionDetail](ahasend/models/template_version_detail.py), [GetTemplateVersionErrorBody](ahasend/errors/get_template_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TemplateVersionDetail](ahasend/models/template_version_detail.py)</code> -- Template version

**On `Failure`**: `error` is <code>[GetTemplateVersionErrorBody](ahasend/errors/get_template_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_template_versions(account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TemplateVersionsResponse, ListTemplateVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a template's published versions, newest first, without their
content. Every publish of a draft makes a version. A template keeps its
50 most recent versions, so the list is not paginated. Get Template
Version returns one version with its content.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.templates.with_raw_response.list_template_versions(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TemplateVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTemplateVersionsErrorBody
```

**Async**

```python
result = await async_client.templates.with_raw_response.list_template_versions(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TemplateVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTemplateVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>template_id</code> | <code>UUID</code> | Template ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[TemplateVersionsResponse](ahasend/models/template_versions_response.py), [ListTemplateVersionsErrorBody](ahasend/errors/list_template_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TemplateVersionsResponse](ahasend/models/template_versions_response.py)</code> -- Template versions

**On `Failure`**: `error` is <code>[ListTemplateVersionsErrorBody](ahasend/errors/list_template_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_templates(account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PaginatedTemplatesResponse, ListTemplatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a cursor-paginated list of the account's transactional
templates, newest first. Campaign designs are a different resource and
never appear here. Each template is listed without its `content`; Get
Template returns it.

A template with no design yet is listed like any other; whether it can
be sent is the send's answer, not this one.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.templates.with_raw_response.list_templates(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedTemplatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTemplatesErrorBody
```

**Async**

```python
result = await async_client.templates.with_raw_response.list_templates(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedTemplatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return (1-100)<br>**Default**: <code>100</code> |
| <code>after</code> | <code>str \| None</code> | Pagination cursor for the next page. Provide the value from `next_cursor` in the response.<br>**Default**: <code>None</code> |
| <code>before</code> | <code>str \| None</code> | Pagination cursor for the previous page. Provide the value from `previous_cursor` in the response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[PaginatedTemplatesResponse](ahasend/models/paginated_templates_response.py), [ListTemplatesErrorBody](ahasend/errors/list_templates_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PaginatedTemplatesResponse](ahasend/models/paginated_templates_response.py)</code> -- Paginated templates

**On `Failure`**: `error` is <code>[ListTemplatesErrorBody](ahasend/errors/list_templates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def publish_template(account_id: UUID, template_id: UUID, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Template, PublishTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Publishes a template's draft, so sends use it, and keeps it as a new
version. The whole draft is published, including changes made in the
dashboard. A template with no draft has nothing to publish and is answered
as it is when its published copy has a body, so the request can be
repeated safely.

The operation takes no request body; one sent is ignored.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.templates.with_raw_response.publish_template(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Template
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PublishTemplateErrorBody
```

**Async**

```python
result = await async_client.templates.with_raw_response.publish_template(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Template
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PublishTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>template_id</code> | <code>UUID</code> | Template ID |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Template](ahasend/models/template.py), [PublishTemplateErrorBody](ahasend/errors/publish_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Template](ahasend/models/template.py)</code> -- Template published

**On `Failure`**: `error` is <code>[PublishTemplateErrorBody](ahasend/errors/publish_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 422, 429, 500, 503 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def restore_template_version(account_id: UUID, template_id: UUID, version_id: UUID, *, idempotency_key: str | None = None, body: RestoreTemplateVersionRequest | RestoreTemplateVersionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Template, RestoreTemplateVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Restores a published version into the template's draft. With
`publish: true` the draft is then published, as Publish Template does;
a version the publish checks refuse is refused before the restore, and
the draft is left as it was.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.templates.with_raw_response.restore_template_version(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Template
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreTemplateVersionErrorBody
```

**Async**

```python
result = await async_client.templates.with_raw_response.restore_template_version(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Template
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreTemplateVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>template_id</code> | <code>UUID</code> | Template ID |
| <code>version_id</code> | <code>UUID</code> | Version ID |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[RestoreTemplateVersionRequest](ahasend/models/restore_template_version_request.py) \| [RestoreTemplateVersionRequestDict](ahasend/models/restore_template_version_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Template](ahasend/models/template.py), [RestoreTemplateVersionErrorBody](ahasend/errors/restore_template_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Template](ahasend/models/template.py)</code> -- Version restored. The Template object is the published copy; `has_draft` says whether a draft is left.

**On `Failure`**: `error` is <code>[RestoreTemplateVersionErrorBody](ahasend/errors/restore_template_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 422, 429, 500, 503 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_template(account_id: UUID, template_id: UUID, body: UpdateTemplateRequest | UpdateTemplateRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Template, UpdateTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes a transactional template. Every field but `name` goes to the
template's draft, the same draft the dashboard edits, and sends use the
published copy until the draft is published: pass `publish: true`, or call
Publish Template. A publish publishes the whole draft, including changes
made in the dashboard. A draft that ends up equal to the published copy is
not kept, and a request that changes nothing changes nothing, so the same
request can be repeated safely.

`name` is not drafted: it changes when the request succeeds, as its last
step. A field the request leaves out is neither changed nor checked,
apart from a custom text kept beside a new design (see
`TemplateContentInput`).

When the template changes in the dashboard or through another request
while this one writes it, the request applies its fields again over the
new draft. It answers 503 when that keeps happening; retry it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.templates.with_raw_response.update_template(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UpdateTemplateRequest(),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Template
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTemplateErrorBody
```

**Async**

```python
result = await async_client.templates.with_raw_response.update_template(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UpdateTemplateRequest(),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Template
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>template_id</code> | <code>UUID</code> | Template ID |
| <code>body</code> | <code>[UpdateTemplateRequest](ahasend/models/update_template_request.py) \| [UpdateTemplateRequestDict](ahasend/models/update_template_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Template](ahasend/models/template.py), [UpdateTemplateErrorBody](ahasend/errors/update_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Template](ahasend/models/template.py)</code> -- Template updated. The Template object is the published copy; `has_draft` says whether a draft is left.

**On `Failure`**: `error` is <code>[UpdateTemplateErrorBody](ahasend/errors/update_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 422, 429, 500, 503 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Utility

> Source: [Utility](ahasend/apis/utility.py)

<details>
<summary><code>def ping(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessResponse, PingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Health check endpoint that returns a simple pong response

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.utility.with_raw_response.ping()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PingErrorBody
```

**Async**

```python
result = await async_client.utility.with_raw_response.ping()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SuccessResponse](ahasend/models/success_response.py), [PingErrorBody](ahasend/errors/ping_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Pong response

**On `Failure`**: `error` is <code>[PingErrorBody](ahasend/errors/ping_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## WebhooksApi

> Source: [WebhooksApi](ahasend/apis/webhooks_api.py)

<details>
<summary><code>def create_webhook(account_id: UUID, body: CreateWebhookRequest | CreateWebhookRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatedWebhook, CreateWebhookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new webhook for event notifications. A `scoped` webhook
requires at least one domain and the key must have write permission for
every supplied domain. A `global` webhook requires
`webhooks:write:all`; supplied domains are accepted but ignored, and
the response contains `domains: []`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.create_webhook(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateWebhookRequest(
        name="some example string", url="https://example.com", scope=ScopeAhaSendApiV2WebhooksApi.GLOBAL
    ),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatedWebhook
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWebhookErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.create_webhook(
    UUID("00000000-0000-0000-0000-000000000000"),
    CreateWebhookRequest(
        name="some example string", url="https://example.com", scope=ScopeAhaSendApiV2WebhooksApi.GLOBAL
    ),
    idempotency_key="user-12345-create-domain-20240101",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatedWebhook
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWebhookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>body</code> | <code>[CreateWebhookRequest](ahasend/models/create_webhook_request.py) \| [CreateWebhookRequestDict](ahasend/models/create_webhook_request.py)</code> | The request body. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional idempotency key for safe request retries. Must be a unique string for each logical request.<br>An identical request with a completed stored outcome returns the original status and body. An in-progress<br>execution returns 409, a changed method/path/body returns 422, and a released 5xx execution may run again.<br>Keys for non-secret responses expire after 24 hours. API-key create responses include a one-time `secret_key`,<br>so successful encrypted replay responses for those operations expire after 5 minutes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[CreatedWebhook](ahasend/models/created_webhook.py), [CreateWebhookErrorBody](ahasend/errors/create_webhook_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatedWebhook](ahasend/models/created_webhook.py)</code> -- Webhook created successfully

**On `Failure`**: `error` is <code>[CreateWebhookErrorBody](ahasend/errors/create_webhook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 422, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_webhook(account_id: UUID, webhook_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessResponse, DeleteWebhookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a webhook. Access requires the global delete role or a delete
role matching at least one associated domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.delete_webhook(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWebhookErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.delete_webhook(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWebhookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>webhook_id</code> | <code>UUID</code> | Webhook ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[SuccessResponse](ahasend/models/success_response.py), [DeleteWebhookErrorBody](ahasend/errors/delete_webhook_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Webhook deleted successfully

**On `Failure`**: `error` is <code>[DeleteWebhookErrorBody](ahasend/errors/delete_webhook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_webhook(account_id: UUID, webhook_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Webhook, GetWebhookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a specific webhook by ID. Access requires the global read role
or a read role matching at least one associated domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.get_webhook(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Webhook
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWebhookErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.get_webhook(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Webhook
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWebhookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>webhook_id</code> | <code>UUID</code> | Webhook ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Webhook](ahasend/models/webhook.py), [GetWebhookErrorBody](ahasend/errors/get_webhook_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Webhook](ahasend/models/webhook.py)</code> -- Webhook details

**On `Failure`**: `error` is <code>[GetWebhookErrorBody](ahasend/errors/get_webhook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_webhooks(account_id: UUID, *, enabled: bool | None = None, on_reception: bool | None = None, on_delivered: bool | None = None, on_transient_error: bool | None = None, on_failed: bool | None = None, on_bounced: bool | None = None, on_suppressed: bool | None = None, on_opened: bool | None = None, on_clicked: bool | None = None, on_suppression_created: bool | None = None, on_dns_error: bool | None = None, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PaginatedWebhooksResponse, GetWebhooksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of webhooks for the account

The global read role sees all webhooks. Domain-scoped read roles return
only webhooks associated with at least one authorized domain.

**Query Parameters:**
- `enabled`: Filter by enabled status
- Event filters: `on_reception`, `on_delivered`, `on_transient_error`, `on_failed`, `on_bounced`, `on_suppressed`, `on_opened`, `on_clicked`, `on_suppression_created`, `on_dns_error`
- `limit`: Maximum number of items to return (1-100, default: 100)
- `after`: Pagination cursor for the next page
- `before`: Pagination cursor for the previous page

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.get_webhooks(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedWebhooksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWebhooksErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.get_webhooks(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PaginatedWebhooksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWebhooksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>enabled</code> | <code>bool \| None</code> | Filter by enabled status<br>**Default**: <code>None</code> |
| <code>on_reception</code> | <code>bool \| None</code> | Filter by reception event trigger<br>**Default**: <code>None</code> |
| <code>on_delivered</code> | <code>bool \| None</code> | Filter by delivery event trigger<br>**Default**: <code>None</code> |
| <code>on_transient_error</code> | <code>bool \| None</code> | Filter by transient error event trigger<br>**Default**: <code>None</code> |
| <code>on_failed</code> | <code>bool \| None</code> | Filter by failure event trigger<br>**Default**: <code>None</code> |
| <code>on_bounced</code> | <code>bool \| None</code> | Filter by bounce event trigger<br>**Default**: <code>None</code> |
| <code>on_suppressed</code> | <code>bool \| None</code> | Filter by suppression event trigger<br>**Default**: <code>None</code> |
| <code>on_opened</code> | <code>bool \| None</code> | Filter by open event trigger<br>**Default**: <code>None</code> |
| <code>on_clicked</code> | <code>bool \| None</code> | Filter by click event trigger<br>**Default**: <code>None</code> |
| <code>on_suppression_created</code> | <code>bool \| None</code> | Filter by suppression creation event trigger<br>**Default**: <code>None</code> |
| <code>on_dns_error</code> | <code>bool \| None</code> | Filter by DNS error event trigger<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return (1-100)<br>**Default**: <code>100</code> |
| <code>after</code> | <code>str \| None</code> | Pagination cursor for the next page. Provide the value provided in `next_cursor` from the response.<br>**Default**: <code>None</code> |
| <code>before</code> | <code>str \| None</code> | Pagination cursor for the previous page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[PaginatedWebhooksResponse](ahasend/models/paginated_webhooks_response.py), [GetWebhooksErrorBody](ahasend/errors/get_webhooks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PaginatedWebhooksResponse](ahasend/models/paginated_webhooks_response.py)</code> -- List of webhooks

**On `Failure`**: `error` is <code>[GetWebhooksErrorBody](ahasend/errors/get_webhooks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_webhook(account_id: UUID, webhook_id: UUID, body: UpdateWebhookRequest | UpdateWebhookRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Webhook, UpdateWebhookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing webhook. Omitted or null fields are unchanged.
Omitted/null `domains` preserves associations, while `[]` clears the
associations of a resulting-scoped webhook. Moving from global to
scoped requires a non-empty `domains` array in the same request. Moving
to global clears associations and ignores supplied domains.

A domain-scoped key must be authorized for the existing webhook and
every newly supplied domain; changing to global requires
`webhooks:write:all`.

**Note:** The webhook secret is not updatable

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.update_webhook(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000"), UpdateWebhookRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Webhook
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWebhookErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.update_webhook(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000"), UpdateWebhookRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Webhook
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWebhookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>UUID</code> | Account ID |
| <code>webhook_id</code> | <code>UUID</code> | Webhook ID |
| <code>body</code> | <code>[UpdateWebhookRequest](ahasend/models/update_webhook_request.py) \| [UpdateWebhookRequestDict](ahasend/models/update_webhook_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](ahasend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](ahasend/core/results.py)&#91;[Webhook](ahasend/models/webhook.py), [UpdateWebhookErrorBody](ahasend/errors/update_webhook_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Webhook](ahasend/models/webhook.py)</code> -- Webhook updated successfully

**On `Failure`**: `error` is <code>[UpdateWebhookErrorBody](ahasend/errors/update_webhook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[ErrorResponse](ahasend/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](ahasend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

