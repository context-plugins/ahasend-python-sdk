# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AhasendClient](ahasend/client.py)

## ApiKeys

> Source: [ApiKeys](ahasend/apis/api_keys.py)

<details>
<summary><code>def create_api_key(account_id: UUID, body: CreateApiKeyRequest | CreateApiKeyRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> V2AccountsApiKeysResponse</code></summary>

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
try:
    response = client.api_keys.create_api_key(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateApiKeyRequest(label="some example string", scopes=["some example string"]),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type V2AccountsApiKeysResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateApiKeyErrorBody
```

**Async**

```python
try:
    response = await async_client.api_keys.create_api_key(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateApiKeyRequest(label="some example string", scopes=["some example string"]),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type V2AccountsApiKeysResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateApiKeyErrorBody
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

**OnSuccess**: <code>[V2AccountsApiKeysResponse](ahasend/models/v2_accounts_api_keys_response.py)</code> -- API key created successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[CreateApiKeyErrorBody](ahasend/errors/create_api_key_error.py)&#93;</code>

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
<summary><code>def delete_api_key(account_id: UUID, key_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> SuccessResponse</code></summary>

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
try:
    response = client.api_keys.delete_api_key(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApiKeyErrorBody
```

**Async**

```python
try:
    response = await async_client.api_keys.delete_api_key(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApiKeyErrorBody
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

**OnSuccess**: <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- API key deleted successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[DeleteApiKeyErrorBody](ahasend/errors/delete_api_key_error.py)&#93;</code>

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
<summary><code>def get_api_key(account_id: UUID, key_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiKey</code></summary>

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
try:
    response = client.api_keys.get_api_key(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type ApiKey
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApiKeyErrorBody
```

**Async**

```python
try:
    response = await async_client.api_keys.get_api_key(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type ApiKey
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApiKeyErrorBody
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

**OnSuccess**: <code>[ApiKey](ahasend/models/api_key.py)</code> -- API key details

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetApiKeyErrorBody](ahasend/errors/get_api_key_error.py)&#93;</code>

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
<summary><code>def get_api_keys(account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> PaginatedApiKeysResponse</code></summary>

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
try:
    response = client.api_keys.get_api_keys(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedApiKeysResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApiKeysErrorBody
```

**Async**

```python
try:
    response = await async_client.api_keys.get_api_keys(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedApiKeysResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApiKeysErrorBody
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

**OnSuccess**: <code>[PaginatedApiKeysResponse](ahasend/models/paginated_api_keys_response.py)</code> -- List of API keys

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetApiKeysErrorBody](ahasend/errors/get_api_keys_error.py)&#93;</code>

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
<summary><code>def update_api_key(account_id: UUID, key_id: UUID, body: UpdateApiKeyRequestUpdateApiKeyAnyOf | UpdateApiKeyRequestUpdateApiKeyAnyOfDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiKey</code></summary>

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
try:
    response = client.api_keys.update_api_key(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UpdateApiKeyRequest(label="some example string"),
    )
    # TODO: Handle 'response' of type ApiKey
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateApiKeyErrorBody
```

**Async**

```python
try:
    response = await async_client.api_keys.update_api_key(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UpdateApiKeyRequest(label="some example string"),
    )
    # TODO: Handle 'response' of type ApiKey
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateApiKeyErrorBody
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

**OnSuccess**: <code>[ApiKey](ahasend/models/api_key.py)</code> -- API key updated successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[UpdateApiKeyErrorBody](ahasend/errors/update_api_key_error.py)&#93;</code>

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
<summary><code>def add_account_member(account_id: UUID, body: AddMemberRequest | AddMemberRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> UserAccount</code></summary>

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
try:
    response = client.accounts.add_account_member(
        UUID("00000000-0000-0000-0000-000000000000"),
        AddMemberRequest(email="user@example.com", role=RoleAddMemberRequest.ADMINISTRATOR),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type UserAccount
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddAccountMemberErrorBody
```

**Async**

```python
try:
    response = await async_client.accounts.add_account_member(
        UUID("00000000-0000-0000-0000-000000000000"),
        AddMemberRequest(email="user@example.com", role=RoleAddMemberRequest.ADMINISTRATOR),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type UserAccount
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddAccountMemberErrorBody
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

**OnSuccess**: <code>[UserAccount](ahasend/models/user_account.py)</code> -- Member added successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[AddAccountMemberErrorBody](ahasend/errors/add_account_member_error.py)&#93;</code>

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
<summary><code>def get_account(account_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> Account</code></summary>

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
try:
    response = client.accounts.get_account(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type Account
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.accounts.get_account(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type Account
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccountErrorBody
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

**OnSuccess**: <code>[Account](ahasend/models/account.py)</code> -- Account details

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetAccountErrorBody](ahasend/errors/get_account_error.py)&#93;</code>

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
<summary><code>def get_account_members(account_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> AccountMembersResponse</code></summary>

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
try:
    response = client.accounts.get_account_members(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type AccountMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccountMembersErrorBody
```

**Async**

```python
try:
    response = await async_client.accounts.get_account_members(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type AccountMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccountMembersErrorBody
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

**OnSuccess**: <code>[AccountMembersResponse](ahasend/models/account_members_response.py)</code> -- List of account members

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetAccountMembersErrorBody](ahasend/errors/get_account_members_error.py)&#93;</code>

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
<summary><code>def remove_account_member(account_id: UUID, user_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> SuccessResponse</code></summary>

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
try:
    response = client.accounts.remove_account_member(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveAccountMemberErrorBody
```

**Async**

```python
try:
    response = await async_client.accounts.remove_account_member(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveAccountMemberErrorBody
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

**OnSuccess**: <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Member removed successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[RemoveAccountMemberErrorBody](ahasend/errors/remove_account_member_error.py)&#93;</code>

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
<summary><code>def update_account(account_id: UUID, body: UpdateAccountRequest | UpdateAccountRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> Account</code></summary>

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
try:
    response = client.accounts.update_account(UUID("00000000-0000-0000-0000-000000000000"), UpdateAccountRequest())
    # TODO: Handle 'response' of type Account
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.accounts.update_account(
        UUID("00000000-0000-0000-0000-000000000000"), UpdateAccountRequest()
    )
    # TODO: Handle 'response' of type Account
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAccountErrorBody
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

**OnSuccess**: <code>[Account](ahasend/models/account.py)</code> -- Account updated successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[UpdateAccountErrorBody](ahasend/errors/update_account_error.py)&#93;</code>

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
<summary><code>def create_campaign_template(account_id: UUID, body: CreateCampaignTemplateRequest | CreateCampaignTemplateRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> CampaignTemplate</code></summary>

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
try:
    response = client.campaign_templates.create_campaign_template(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateCampaignTemplateRequest(name="some example string"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type CampaignTemplate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCampaignTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.campaign_templates.create_campaign_template(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateCampaignTemplateRequest(name="some example string"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type CampaignTemplate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCampaignTemplateErrorBody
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

**OnSuccess**: <code>[CampaignTemplate](ahasend/models/campaign_template.py)</code> -- Campaign template created

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[CreateCampaignTemplateErrorBody](ahasend/errors/create_campaign_template_error.py)&#93;</code>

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
<summary><code>def delete_campaign_template(account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> SuccessResponse</code></summary>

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
try:
    response = client.campaign_templates.delete_campaign_template(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCampaignTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.campaign_templates.delete_campaign_template(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCampaignTemplateErrorBody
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

**OnSuccess**: <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Campaign template deleted

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[DeleteCampaignTemplateErrorBody](ahasend/errors/delete_campaign_template_error.py)&#93;</code>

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
<summary><code>def get_campaign_template(account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> CampaignTemplate</code></summary>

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
try:
    response = client.campaign_templates.get_campaign_template(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type CampaignTemplate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCampaignTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.campaign_templates.get_campaign_template(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type CampaignTemplate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCampaignTemplateErrorBody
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

**OnSuccess**: <code>[CampaignTemplate](ahasend/models/campaign_template.py)</code> -- Campaign template

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetCampaignTemplateErrorBody](ahasend/errors/get_campaign_template_error.py)&#93;</code>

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
<summary><code>def list_campaign_templates(account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> PaginatedCampaignTemplatesResponse</code></summary>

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
try:
    response = client.campaign_templates.list_campaign_templates(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedCampaignTemplatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCampaignTemplatesErrorBody
```

**Async**

```python
try:
    response = await async_client.campaign_templates.list_campaign_templates(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type PaginatedCampaignTemplatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCampaignTemplatesErrorBody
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

**OnSuccess**: <code>[PaginatedCampaignTemplatesResponse](ahasend/models/paginated_campaign_templates_response.py)</code> -- Paginated campaign templates

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[ListCampaignTemplatesErrorBody](ahasend/errors/list_campaign_templates_error.py)&#93;</code>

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
<summary><code>def update_campaign_template(account_id: UUID, template_id: UUID, body: UpdateCampaignTemplateRequest | UpdateCampaignTemplateRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> CampaignTemplate</code></summary>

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
try:
    response = client.campaign_templates.update_campaign_template(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UpdateCampaignTemplateRequest(),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type CampaignTemplate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCampaignTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.campaign_templates.update_campaign_template(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UpdateCampaignTemplateRequest(),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type CampaignTemplate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCampaignTemplateErrorBody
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

**OnSuccess**: <code>[CampaignTemplate](ahasend/models/campaign_template.py)</code> -- Campaign template updated

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[UpdateCampaignTemplateErrorBody](ahasend/errors/update_campaign_template_error.py)&#93;</code>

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
<summary><code>def create_campaign(account_id: UUID, body: CreateCampaignRequest | CreateCampaignRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> Campaign</code></summary>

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
try:
    response = client.campaigns.create_campaign(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateCampaignRequest(name="some example string"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type Campaign
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCampaignErrorBody
```

**Async**

```python
try:
    response = await async_client.campaigns.create_campaign(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateCampaignRequest(name="some example string"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type Campaign
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCampaignErrorBody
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

**OnSuccess**: <code>[Campaign](ahasend/models/campaign.py)</code> -- Campaign created

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[CreateCampaignErrorBody](ahasend/errors/create_campaign_error.py)&#93;</code>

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
<summary><code>def delete_campaign(account_id: UUID, campaign_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> SuccessResponse</code></summary>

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
try:
    response = client.campaigns.delete_campaign(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCampaignErrorBody
```

**Async**

```python
try:
    response = await async_client.campaigns.delete_campaign(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCampaignErrorBody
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

**OnSuccess**: <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Campaign deleted

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[DeleteCampaignErrorBody](ahasend/errors/delete_campaign_error.py)&#93;</code>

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
<summary><code>def duplicate_campaign(account_id: UUID, campaign_id: UUID, *, idempotency_key: str | None = None, body: DuplicateCampaignRequest | DuplicateCampaignRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Campaign</code></summary>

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
try:
    response = client.campaigns.duplicate_campaign(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type Campaign
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DuplicateCampaignErrorBody
```

**Async**

```python
try:
    response = await async_client.campaigns.duplicate_campaign(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type Campaign
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DuplicateCampaignErrorBody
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

**OnSuccess**: <code>[Campaign](ahasend/models/campaign.py)</code> -- Campaign duplicated

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[DuplicateCampaignErrorBody](ahasend/errors/duplicate_campaign_error.py)&#93;</code>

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
<summary><code>def get_campaign(account_id: UUID, campaign_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> Campaign</code></summary>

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
try:
    response = client.campaigns.get_campaign(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type Campaign
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCampaignErrorBody
```

**Async**

```python
try:
    response = await async_client.campaigns.get_campaign(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type Campaign
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCampaignErrorBody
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

**OnSuccess**: <code>[Campaign](ahasend/models/campaign.py)</code> -- Campaign

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetCampaignErrorBody](ahasend/errors/get_campaign_error.py)&#93;</code>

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
<summary><code>def get_campaign_stats(account_id: UUID, campaign_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> CampaignStats</code></summary>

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
try:
    response = client.campaigns.get_campaign_stats(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type CampaignStats
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCampaignStatsErrorBody
```

**Async**

```python
try:
    response = await async_client.campaigns.get_campaign_stats(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type CampaignStats
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCampaignStatsErrorBody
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

**OnSuccess**: <code>[CampaignStats](ahasend/models/campaign_stats.py)</code> -- Campaign stats

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetCampaignStatsErrorBody](ahasend/errors/get_campaign_stats_error.py)&#93;</code>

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
<summary><code>def list_campaign_recipients(account_id: UUID, campaign_id: UUID, *, status: str | None = None, bounce_classification: str | None = None, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> PaginatedCampaignRecipientsResponse</code></summary>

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
try:
    response = client.campaigns.list_campaign_recipients(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type PaginatedCampaignRecipientsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCampaignRecipientsErrorBody
```

**Async**

```python
try:
    response = await async_client.campaigns.list_campaign_recipients(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type PaginatedCampaignRecipientsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCampaignRecipientsErrorBody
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

**OnSuccess**: <code>[PaginatedCampaignRecipientsResponse](ahasend/models/paginated_campaign_recipients_response.py)</code> -- Paginated campaign recipients

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[ListCampaignRecipientsErrorBody](ahasend/errors/list_campaign_recipients_error.py)&#93;</code>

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
<summary><code>def list_campaigns(account_id: UUID, *, status: CampaignStatusOrStr | None = None, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> PaginatedCampaignsResponse</code></summary>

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
try:
    response = client.campaigns.list_campaigns(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedCampaignsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCampaignsErrorBody
```

**Async**

```python
try:
    response = await async_client.campaigns.list_campaigns(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedCampaignsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCampaignsErrorBody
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

**OnSuccess**: <code>[PaginatedCampaignsResponse](ahasend/models/paginated_campaigns_response.py)</code> -- Paginated campaigns

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[ListCampaignsErrorBody](ahasend/errors/list_campaigns_error.py)&#93;</code>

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
<summary><code>def send_campaign(account_id: UUID, campaign_id: UUID, *, idempotency_key: str | None = None, body: SendCampaignRequest | SendCampaignRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CampaignSend</code></summary>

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
try:
    response = client.campaigns.send_campaign(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type CampaignSend
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SendCampaignErrorBody
```

**Async**

```python
try:
    response = await async_client.campaigns.send_campaign(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type CampaignSend
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SendCampaignErrorBody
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

**OnSuccess**: <code>[CampaignSend](ahasend/models/campaign_send.py)</code> -- The send was accepted. The campaign is in `validating`, as the send left it.

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[SendCampaignErrorBody](ahasend/errors/send_campaign_error.py)&#93;</code>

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
<summary><code>def test_campaign(account_id: UUID, campaign_id: UUID, body: TestCampaignRequest | TestCampaignRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> CampaignTest</code></summary>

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
try:
    response = client.campaigns.test_campaign(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        TestCampaignRequest(to=["some example string"]),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type CampaignTest
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TestCampaignErrorBody
```

**Async**

```python
try:
    response = await async_client.campaigns.test_campaign(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        TestCampaignRequest(to=["some example string"]),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type CampaignTest
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TestCampaignErrorBody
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

**OnSuccess**: <code>[CampaignTest](ahasend/models/campaign_test.py)</code> -- What the test send did. With `result_unknown`, the test may have gone out.

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[TestCampaignErrorBody](ahasend/errors/test_campaign_error.py)&#93;</code>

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
<summary><code>def unschedule_campaign(account_id: UUID, campaign_id: UUID, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> Campaign</code></summary>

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
try:
    response = client.campaigns.unschedule_campaign(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type Campaign
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnscheduleCampaignErrorBody
```

**Async**

```python
try:
    response = await async_client.campaigns.unschedule_campaign(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type Campaign
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnscheduleCampaignErrorBody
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

**OnSuccess**: <code>[Campaign](ahasend/models/campaign.py)</code> -- The campaign, back in `draft`

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[UnscheduleCampaignErrorBody](ahasend/errors/unschedule_campaign_error.py)&#93;</code>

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
<summary><code>def update_campaign(account_id: UUID, campaign_id: UUID, body: UpdateCampaignRequest | UpdateCampaignRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> Campaign</code></summary>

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
try:
    response = client.campaigns.update_campaign(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UpdateCampaignRequest(),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type Campaign
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCampaignErrorBody
```

**Async**

```python
try:
    response = await async_client.campaigns.update_campaign(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UpdateCampaignRequest(),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type Campaign
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCampaignErrorBody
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

**OnSuccess**: <code>[Campaign](ahasend/models/campaign.py)</code> -- Campaign updated

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[UpdateCampaignErrorBody](ahasend/errors/update_campaign_error.py)&#93;</code>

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
<summary><code>def batch_upsert_contacts(account_id: UUID, body: BatchUpsertContactsRequest | BatchUpsertContactsRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchUpsertContactsResponse</code></summary>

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
try:
    response = client.contacts.batch_upsert_contacts(
        UUID("00000000-0000-0000-0000-000000000000"),
        BatchUpsertContactsRequest(data=[BatchUpsertContactInput(email="user@example.com")]),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type BatchUpsertContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchUpsertContactsErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.batch_upsert_contacts(
        UUID("00000000-0000-0000-0000-000000000000"),
        BatchUpsertContactsRequest(data=[BatchUpsertContactInput(email="user@example.com")]),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type BatchUpsertContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchUpsertContactsErrorBody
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

**OnSuccess**: <code>[BatchUpsertContactsResponse](ahasend/models/batch_upsert_contacts_response.py)</code> -- Ordered per-contact outcomes

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[BatchUpsertContactsErrorBody](ahasend/errors/batch_upsert_contacts_error.py)&#93;</code>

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
<summary><code>def create_contact(account_id: UUID, body: CreateContactRequest | CreateContactRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> Contact</code></summary>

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
try:
    response = client.contacts.create_contact(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateContactRequest(email="user@example.com"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type Contact
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateContactErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.create_contact(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateContactRequest(email="user@example.com"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type Contact
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateContactErrorBody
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

**OnSuccess**: <code>[Contact](ahasend/models/contact.py)</code> -- Contact created successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[CreateContactErrorBody](ahasend/errors/create_contact_error.py)&#93;</code>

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
<summary><code>def delete_contact(account_id: UUID, id_or_email: str, *, request_options: RequestOptionsOrDict | None = None) -> SuccessResponse</code></summary>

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
try:
    response = client.contacts.delete_contact(UUID("00000000-0000-0000-0000-000000000000"), "some example string")
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteContactErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.delete_contact(
        UUID("00000000-0000-0000-0000-000000000000"), "some example string"
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteContactErrorBody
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

**OnSuccess**: <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Contact deleted

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[DeleteContactErrorBody](ahasend/errors/delete_contact_error.py)&#93;</code>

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
<summary><code>def get_contact(account_id: UUID, id_or_email: str, *, request_options: RequestOptionsOrDict | None = None) -> Contact</code></summary>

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
try:
    response = client.contacts.get_contact(UUID("00000000-0000-0000-0000-000000000000"), "some example string")
    # TODO: Handle 'response' of type Contact
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContactErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.get_contact(
        UUID("00000000-0000-0000-0000-000000000000"), "some example string"
    )
    # TODO: Handle 'response' of type Contact
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContactErrorBody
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

**OnSuccess**: <code>[Contact](ahasend/models/contact.py)</code> -- Contact

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetContactErrorBody](ahasend/errors/get_contact_error.py)&#93;</code>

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
<summary><code>def get_contacts(account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, email: EmailStr | None = None, status: StatusOrStr | None = None, subscribed: bool | None = None, from_time: RFC3339DateTime | None = None, to_time: RFC3339DateTime | None = None, request_options: RequestOptionsOrDict | None = None) -> PaginatedContactsResponse</code></summary>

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
try:
    response = client.contacts.get_contacts(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContactsErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.get_contacts(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContactsErrorBody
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

**OnSuccess**: <code>[PaginatedContactsResponse](ahasend/models/paginated_contacts_response.py)</code> -- Paginated contacts

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetContactsErrorBody](ahasend/errors/get_contacts_error.py)&#93;</code>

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
<summary><code>def update_contact(account_id: UUID, id_or_email: str, body: UpdateContactRequest | UpdateContactRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> Contact</code></summary>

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
try:
    response = client.contacts.update_contact(
        UUID("00000000-0000-0000-0000-000000000000"), "some example string", UpdateContactRequest()
    )
    # TODO: Handle 'response' of type Contact
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateContactErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.update_contact(
        UUID("00000000-0000-0000-0000-000000000000"), "some example string", UpdateContactRequest()
    )
    # TODO: Handle 'response' of type Contact
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateContactErrorBody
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

**OnSuccess**: <code>[Contact](ahasend/models/contact.py)</code> -- Updated contact

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[UpdateContactErrorBody](ahasend/errors/update_contact_error.py)&#93;</code>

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
<summary><code>def check_domain_dns(account_id: UUID, domain: str, *, request_options: RequestOptionsOrDict | None = None) -> Domain</code></summary>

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
try:
    response = client.domains.check_domain_dns(UUID("00000000-0000-0000-0000-000000000000"), "example.com")
    # TODO: Handle 'response' of type Domain
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CheckDomainDnsErrorBody
```

**Async**

```python
try:
    response = await async_client.domains.check_domain_dns(UUID("00000000-0000-0000-0000-000000000000"), "example.com")
    # TODO: Handle 'response' of type Domain
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CheckDomainDnsErrorBody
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

**OnSuccess**: <code>[Domain](ahasend/models/domain.py)</code> -- Domain DNS status

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[CheckDomainDnsErrorBody](ahasend/errors/check_domain_dns_error.py)&#93;</code>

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
<summary><code>def create_domain(account_id: UUID, body: CreateDomainRequest | CreateDomainRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> Domain</code></summary>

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
try:
    response = client.domains.create_domain(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateDomainRequest(domain="example.com"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type Domain
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDomainErrorBody
```

**Async**

```python
try:
    response = await async_client.domains.create_domain(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateDomainRequest(domain="example.com"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type Domain
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDomainErrorBody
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

**OnSuccess**: <code>[Domain](ahasend/models/domain.py)</code> -- Domain created successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[CreateDomainErrorBody](ahasend/errors/create_domain_error.py)&#93;</code>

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
<summary><code>def delete_domain(account_id: UUID, domain: str, *, request_options: RequestOptionsOrDict | None = None) -> SuccessResponse</code></summary>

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
try:
    response = client.domains.delete_domain(UUID("00000000-0000-0000-0000-000000000000"), "example.com")
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDomainErrorBody
```

**Async**

```python
try:
    response = await async_client.domains.delete_domain(UUID("00000000-0000-0000-0000-000000000000"), "example.com")
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDomainErrorBody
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

**OnSuccess**: <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Domain deleted successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[DeleteDomainErrorBody](ahasend/errors/delete_domain_error.py)&#93;</code>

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
<summary><code>def get_domain(account_id: UUID, domain: str, *, request_options: RequestOptionsOrDict | None = None) -> Domain</code></summary>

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
try:
    response = client.domains.get_domain(UUID("00000000-0000-0000-0000-000000000000"), "example.com")
    # TODO: Handle 'response' of type Domain
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDomainErrorBody
```

**Async**

```python
try:
    response = await async_client.domains.get_domain(UUID("00000000-0000-0000-0000-000000000000"), "example.com")
    # TODO: Handle 'response' of type Domain
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDomainErrorBody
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

**OnSuccess**: <code>[Domain](ahasend/models/domain.py)</code> -- Domain details

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetDomainErrorBody](ahasend/errors/get_domain_error.py)&#93;</code>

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
<summary><code>def get_domains(account_id: UUID, *, dns_valid: bool | None = None, sending_type: SendingTypeGetDomainsOrStr | None = None, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> PaginatedDomainsResponse</code></summary>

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
try:
    response = client.domains.get_domains(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedDomainsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDomainsErrorBody
```

**Async**

```python
try:
    response = await async_client.domains.get_domains(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedDomainsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDomainsErrorBody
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

**OnSuccess**: <code>[PaginatedDomainsResponse](ahasend/models/paginated_domains_response.py)</code> -- List of domains

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetDomainsErrorBody](ahasend/errors/get_domains_error.py)&#93;</code>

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
<summary><code>def update_domain(account_id: UUID, domain: str, body: UpdateDomainRequest | UpdateDomainRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> Domain</code></summary>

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
try:
    response = client.domains.update_domain(
        UUID("00000000-0000-0000-0000-000000000000"), "example.com", UpdateDomainRequest()
    )
    # TODO: Handle 'response' of type Domain
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDomainErrorBody
```

**Async**

```python
try:
    response = await async_client.domains.update_domain(
        UUID("00000000-0000-0000-0000-000000000000"), "example.com", UpdateDomainRequest()
    )
    # TODO: Handle 'response' of type Domain
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDomainErrorBody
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

**OnSuccess**: <code>[Domain](ahasend/models/domain.py)</code> -- Domain updated successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[UpdateDomainErrorBody](ahasend/errors/update_domain_error.py)&#93;</code>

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
<summary><code>def send_email(body: Email | EmailDict, *, request_options: RequestOptionsOrDict | None = None) -> SuccessfulResponse</code></summary>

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
try:
    response = client.email_api.send_email(
        Email(
            from_=ContactAhaSendEmailApi(email="some example string"),
            recipients=[ContactAhaSendEmailApi(email="some example string")],
            content=Content(subject="some example string"),
        ),
    )
    # TODO: Handle 'response' of type SuccessfulResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SendEmailErrorBody
```

**Async**

```python
try:
    response = await async_client.email_api.send_email(
        Email(
            from_=ContactAhaSendEmailApi(email="some example string"),
            recipients=[ContactAhaSendEmailApi(email="some example string")],
            content=Content(subject="some example string"),
        ),
    )
    # TODO: Handle 'response' of type SuccessfulResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SendEmailErrorBody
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

**OnSuccess**: <code>[SuccessfulResponse](ahasend/models/successful_response.py)</code> -- Request was accepted. This doesn't necessarily mean immediate delivery or even queueing of the emails for delivery. It just means that the request was well-formed and accepted, but you need to check the response for success_count and fail_count to make sure about the status of your request.

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[SendEmailErrorBody](ahasend/errors/send_email_error.py)&#93;</code>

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
<summary><code>def batch_add_list_contacts(account_id: UUID, list_id: UUID, body: BatchAddListContactsRequest | BatchAddListContactsRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchAddListContactsResponse</code></summary>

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
try:
    response = client.lists.batch_add_list_contacts(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        BatchAddListContactsRequest(data=[BatchAddListContactInput()]),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type BatchAddListContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchAddListContactsErrorBody
```

**Async**

```python
try:
    response = await async_client.lists.batch_add_list_contacts(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        BatchAddListContactsRequest(data=[BatchAddListContactInput()]),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type BatchAddListContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchAddListContactsErrorBody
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

**OnSuccess**: <code>[BatchAddListContactsResponse](ahasend/models/batch_add_list_contacts_response.py)</code> -- Ordered per-entry outcomes

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[BatchAddListContactsErrorBody](ahasend/errors/batch_add_list_contacts_error.py)&#93;</code>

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
<summary><code>def create_list(account_id: UUID, body: CreateContactListRequest | CreateContactListRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ContactList</code></summary>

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
try:
    response = client.lists.create_list(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateContactListRequest(name="some example string"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type ContactList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateListErrorBody
```

**Async**

```python
try:
    response = await async_client.lists.create_list(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateContactListRequest(name="some example string"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type ContactList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateListErrorBody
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

**OnSuccess**: <code>[ContactList](ahasend/models/contact_list.py)</code> -- List created successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[CreateListErrorBody](ahasend/errors/create_list_error.py)&#93;</code>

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
<summary><code>def delete_list(account_id: UUID, list_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> SuccessResponse</code></summary>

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
try:
    response = client.lists.delete_list(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteListErrorBody
```

**Async**

```python
try:
    response = await async_client.lists.delete_list(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteListErrorBody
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

**OnSuccess**: <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- List deleted

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[DeleteListErrorBody](ahasend/errors/delete_list_error.py)&#93;</code>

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
<summary><code>def delete_list_contact(account_id: UUID, list_id: UUID, id_or_email: str, *, request_options: RequestOptionsOrDict | None = None) -> SuccessResponse</code></summary>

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
try:
    response = client.lists.delete_list_contact(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        "some example string",
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteListContactErrorBody
```

**Async**

```python
try:
    response = await async_client.lists.delete_list_contact(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        "some example string",
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteListContactErrorBody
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

**OnSuccess**: <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Contact removed from the list

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[DeleteListContactErrorBody](ahasend/errors/delete_list_contact_error.py)&#93;</code>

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
<summary><code>def get_contact_lists(account_id: UUID, id_or_email: str, *, limit: int | None = 100, after: str | None = None, before: str | None = None, subscription_status: SubscriptionStatusVariantIvzoybOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> PaginatedListContactsResponse</code></summary>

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
try:
    response = client.lists.get_contact_lists(UUID("00000000-0000-0000-0000-000000000000"), "some example string")
    # TODO: Handle 'response' of type PaginatedListContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContactListsErrorBody
```

**Async**

```python
try:
    response = await async_client.lists.get_contact_lists(
        UUID("00000000-0000-0000-0000-000000000000"), "some example string"
    )
    # TODO: Handle 'response' of type PaginatedListContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContactListsErrorBody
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

**OnSuccess**: <code>[PaginatedListContactsResponse](ahasend/models/paginated_list_contacts_response.py)</code> -- Paginated list memberships, each with its list embedded

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetContactListsErrorBody](ahasend/errors/get_contact_lists_error.py)&#93;</code>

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
<summary><code>def get_list(account_id: UUID, list_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ContactList</code></summary>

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
try:
    response = client.lists.get_list(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type ContactList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetListErrorBody
```

**Async**

```python
try:
    response = await async_client.lists.get_list(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type ContactList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetListErrorBody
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

**OnSuccess**: <code>[ContactList](ahasend/models/contact_list.py)</code> -- List

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetListErrorBody](ahasend/errors/get_list_error.py)&#93;</code>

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
<summary><code>def get_list_contacts(account_id: UUID, list_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, subscription_status: SubscriptionStatusVariantIvzoybOrStr | None = None, email: EmailStr | None = None, include_contacts: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> PaginatedListContactsResponse</code></summary>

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
try:
    response = client.lists.get_list_contacts(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type PaginatedListContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetListContactsErrorBody
```

**Async**

```python
try:
    response = await async_client.lists.get_list_contacts(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type PaginatedListContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetListContactsErrorBody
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

**OnSuccess**: <code>[PaginatedListContactsResponse](ahasend/models/paginated_list_contacts_response.py)</code> -- Paginated list memberships

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetListContactsErrorBody](ahasend/errors/get_list_contacts_error.py)&#93;</code>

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
<summary><code>def get_lists(account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, name: str | None = None, request_options: RequestOptionsOrDict | None = None) -> PaginatedContactListsResponse</code></summary>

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
try:
    response = client.lists.get_lists(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedContactListsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetListsErrorBody
```

**Async**

```python
try:
    response = await async_client.lists.get_lists(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedContactListsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetListsErrorBody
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

**OnSuccess**: <code>[PaginatedContactListsResponse](ahasend/models/paginated_contact_lists_response.py)</code> -- Paginated lists

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetListsErrorBody](ahasend/errors/get_lists_error.py)&#93;</code>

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
<summary><code>def update_list(account_id: UUID, list_id: UUID, body: UpdateContactListRequest | UpdateContactListRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ContactList</code></summary>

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
try:
    response = client.lists.update_list(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UpdateContactListRequest(),
    )
    # TODO: Handle 'response' of type ContactList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateListErrorBody
```

**Async**

```python
try:
    response = await async_client.lists.update_list(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UpdateContactListRequest(),
    )
    # TODO: Handle 'response' of type ContactList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateListErrorBody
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

**OnSuccess**: <code>[ContactList](ahasend/models/contact_list.py)</code> -- Updated list

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[UpdateListErrorBody](ahasend/errors/update_list_error.py)&#93;</code>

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
<summary><code>def upsert_list_contact(account_id: UUID, list_id: UUID, id_or_email: str, body: UpsertListContactRequest | UpsertListContactRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ListContact</code></summary>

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
try:
    response = client.lists.upsert_list_contact(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        "some example string",
        UpsertListContactRequest(),
    )
    # TODO: Handle 'response' of type ListContact
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpsertListContactErrorBody
```

**Async**

```python
try:
    response = await async_client.lists.upsert_list_contact(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        "some example string",
        UpsertListContactRequest(),
    )
    # TODO: Handle 'response' of type ListContact
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpsertListContactErrorBody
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

**OnSuccess**: <code>[ListContact](ahasend/models/list_contact.py)</code> -- The membership, whether this request created it or updated one

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[UpsertListContactErrorBody](ahasend/errors/upsert_list_contact_error.py)&#93;</code>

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
<summary><code>def cancel_message(account_id: UUID, message_id: str, *, request_options: RequestOptionsOrDict | None = None) -> SuccessResponse</code></summary>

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
try:
    response = client.messages.cancel_message(UUID("00000000-0000-0000-0000-000000000000"), "some example string")
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelMessageErrorBody
```

**Async**

```python
try:
    response = await async_client.messages.cancel_message(
        UUID("00000000-0000-0000-0000-000000000000"), "some example string"
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelMessageErrorBody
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

**OnSuccess**: <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Scheduled message is cancelled

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[CancelMessageErrorBody](ahasend/errors/cancel_message_error.py)&#93;</code>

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
<summary><code>def create_conversation_message(account_id: UUID, body: CreateConversationMessageRequest | CreateConversationMessageRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateMessageResponse</code></summary>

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
try:
    response = client.messages.create_conversation_message(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateConversationMessageRequest(
            from_=Address(email="user@example.com"),
            to=[Address(email="user@example.com")],
            subject="some example string",
        ),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type CreateMessageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConversationMessageErrorBody
```

**Async**

```python
try:
    response = await async_client.messages.create_conversation_message(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateConversationMessageRequest(
            from_=Address(email="user@example.com"),
            to=[Address(email="user@example.com")],
            subject="some example string",
        ),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type CreateMessageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConversationMessageErrorBody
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

**OnSuccess**: <code>[CreateMessageResponse](ahasend/models/create_message_response.py)</code> -- Message created successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[CreateConversationMessageErrorBody](ahasend/errors/create_conversation_message_error.py)&#93;</code>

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
<summary><code>def create_message(account_id: UUID, body: CreateMessageRequest | CreateMessageRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateMessageResponse</code></summary>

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
try:
    response = client.messages.create_message(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateMessageRequest(
            from_=Address(email="user@example.com"),
            recipients=[Recipient(email="user@example.com")],
            subject="some example string",
        ),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type CreateMessageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMessageErrorBody
```

**Async**

```python
try:
    response = await async_client.messages.create_message(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateMessageRequest(
            from_=Address(email="user@example.com"),
            recipients=[Recipient(email="user@example.com")],
            subject="some example string",
        ),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type CreateMessageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMessageErrorBody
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

**OnSuccess**: <code>[CreateMessageResponse](ahasend/models/create_message_response.py)</code> -- Message created successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[CreateMessageErrorBody](ahasend/errors/create_message_error.py)&#93;</code>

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
<summary><code>def create_template_message(account_id: UUID, body: CreateTemplateMessageRequest | CreateTemplateMessageRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateMessageResponse</code></summary>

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
try:
    response = client.messages.create_template_message(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateTemplateMessageRequest(
            template_id=UUID("00000000-0000-0000-0000-000000000000"), recipients=[Recipient(email="user@example.com")]
        ),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type CreateMessageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTemplateMessageErrorBody
```

**Async**

```python
try:
    response = await async_client.messages.create_template_message(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateTemplateMessageRequest(
            template_id=UUID("00000000-0000-0000-0000-000000000000"), recipients=[Recipient(email="user@example.com")]
        ),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type CreateMessageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTemplateMessageErrorBody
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

**OnSuccess**: <code>[CreateMessageResponse](ahasend/models/create_message_response.py)</code> -- Message created successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[CreateTemplateMessageErrorBody](ahasend/errors/create_template_message_error.py)&#93;</code>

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
<summary><code>def get_message(account_id: UUID, message_id: str, *, request_options: RequestOptionsOrDict | None = None) -> Message</code></summary>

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
try:
    response = client.messages.get_message(UUID("00000000-0000-0000-0000-000000000000"), "some example string")
    # TODO: Handle 'response' of type Message
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMessageErrorBody
```

**Async**

```python
try:
    response = await async_client.messages.get_message(
        UUID("00000000-0000-0000-0000-000000000000"), "some example string"
    )
    # TODO: Handle 'response' of type Message
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMessageErrorBody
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

**OnSuccess**: <code>[Message](ahasend/models/message.py)</code> -- Message details

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetMessageErrorBody](ahasend/errors/get_message_error.py)&#93;</code>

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
<summary><code>def get_messages(account_id: UUID, *, status: str | None = None, sender: EmailStr | None = None, recipient: EmailStr | None = None, subject: str | None = None, message_id_header: str | None = None, tags: str | None = None, from_time: RFC3339DateTime | None = None, to_time: RFC3339DateTime | None = None, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> PaginatedMessagesResponse</code></summary>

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
try:
    response = client.messages.get_messages(
        UUID("00000000-0000-0000-0000-000000000000"),
        status="Bounced,Failed",
        tags="billing,urgent",
        from_time=datetime(2023, 12, 25, 10, 30, 0, tzinfo=timezone.utc),
        to_time=datetime(2023, 12, 26, 10, 30, 0, tzinfo=timezone.utc),
    )
    # TODO: Handle 'response' of type PaginatedMessagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMessagesErrorBody
```

**Async**

```python
try:
    response = await async_client.messages.get_messages(
        UUID("00000000-0000-0000-0000-000000000000"),
        status="Bounced,Failed",
        tags="billing,urgent",
        from_time=datetime(2023, 12, 25, 10, 30, 0, tzinfo=timezone.utc),
        to_time=datetime(2023, 12, 26, 10, 30, 0, tzinfo=timezone.utc),
    )
    # TODO: Handle 'response' of type PaginatedMessagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMessagesErrorBody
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

**OnSuccess**: <code>[PaginatedMessagesResponse](ahasend/models/paginated_messages_response.py)</code> -- List of messages

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetMessagesErrorBody](ahasend/errors/get_messages_error.py)&#93;</code>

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
<summary><code>def create_route(account_id: UUID, body: CreateRouteRequest | CreateRouteRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> CreatedRoute</code></summary>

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
try:
    response = client.routes.create_route(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateRouteRequest(name="some example string", url="https://example.com", recipient="some example string"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type CreatedRoute
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRouteErrorBody
```

**Async**

```python
try:
    response = await async_client.routes.create_route(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateRouteRequest(name="some example string", url="https://example.com", recipient="some example string"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type CreatedRoute
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRouteErrorBody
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

**OnSuccess**: <code>[CreatedRoute](ahasend/models/created_route.py)</code> -- Route created successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[CreateRouteErrorBody](ahasend/errors/create_route_error.py)&#93;</code>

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
<summary><code>def delete_route(account_id: UUID, route_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> SuccessResponse</code></summary>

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
try:
    response = client.routes.delete_route(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRouteErrorBody
```

**Async**

```python
try:
    response = await async_client.routes.delete_route(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRouteErrorBody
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

**OnSuccess**: <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Route deleted successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[DeleteRouteErrorBody](ahasend/errors/delete_route_error.py)&#93;</code>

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
<summary><code>def get_route(account_id: UUID, route_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> Route</code></summary>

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
try:
    response = client.routes.get_route(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type Route
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRouteErrorBody
```

**Async**

```python
try:
    response = await async_client.routes.get_route(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type Route
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRouteErrorBody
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

**OnSuccess**: <code>[Route](ahasend/models/route.py)</code> -- Route details

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetRouteErrorBody](ahasend/errors/get_route_error.py)&#93;</code>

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
<summary><code>def get_routes(account_id: UUID, *, domain: str | None = None, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> PaginatedRoutesResponse</code></summary>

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
try:
    response = client.routes.get_routes(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedRoutesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRoutesErrorBody
```

**Async**

```python
try:
    response = await async_client.routes.get_routes(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedRoutesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRoutesErrorBody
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

**OnSuccess**: <code>[PaginatedRoutesResponse](ahasend/models/paginated_routes_response.py)</code> -- List of routes

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetRoutesErrorBody](ahasend/errors/get_routes_error.py)&#93;</code>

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
<summary><code>def update_route(account_id: UUID, route_id: UUID, body: UpdateRouteRequest | UpdateRouteRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> Route</code></summary>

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
try:
    response = client.routes.update_route(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000"), UpdateRouteRequest()
    )
    # TODO: Handle 'response' of type Route
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRouteErrorBody
```

**Async**

```python
try:
    response = await async_client.routes.update_route(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000"), UpdateRouteRequest()
    )
    # TODO: Handle 'response' of type Route
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRouteErrorBody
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

**OnSuccess**: <code>[Route](ahasend/models/route.py)</code> -- Route updated successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[UpdateRouteErrorBody](ahasend/errors/update_route_error.py)&#93;</code>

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
<summary><code>def create_smtp_credential(account_id: UUID, body: CreateSmtpCredentialRequest | CreateSmtpCredentialRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> CreatedSmtpCredential</code></summary>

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
try:
    response = client.smtp_credentials.create_smtp_credential(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateSmtpCredentialRequest(name="some example string", scope=Scope.GLOBAL),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type CreatedSmtpCredential
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSmtpCredentialErrorBody
```

**Async**

```python
try:
    response = await async_client.smtp_credentials.create_smtp_credential(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateSmtpCredentialRequest(name="some example string", scope=Scope.GLOBAL),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type CreatedSmtpCredential
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSmtpCredentialErrorBody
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

**OnSuccess**: <code>[CreatedSmtpCredential](ahasend/models/created_smtp_credential.py)</code> -- SMTP credential created successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[CreateSmtpCredentialErrorBody](ahasend/errors/create_smtp_credential_error.py)&#93;</code>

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
<summary><code>def delete_smtp_credential(account_id: UUID, smtp_credential_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> SuccessResponse</code></summary>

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
try:
    response = client.smtp_credentials.delete_smtp_credential(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSmtpCredentialErrorBody
```

**Async**

```python
try:
    response = await async_client.smtp_credentials.delete_smtp_credential(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSmtpCredentialErrorBody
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

**OnSuccess**: <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- SMTP credential deleted successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[DeleteSmtpCredentialErrorBody](ahasend/errors/delete_smtp_credential_error.py)&#93;</code>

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
<summary><code>def get_smtp_credential(account_id: UUID, smtp_credential_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> SmtpCredential</code></summary>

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
try:
    response = client.smtp_credentials.get_smtp_credential(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SmtpCredential
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSmtpCredentialErrorBody
```

**Async**

```python
try:
    response = await async_client.smtp_credentials.get_smtp_credential(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SmtpCredential
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSmtpCredentialErrorBody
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

**OnSuccess**: <code>[SmtpCredential](ahasend/models/smtp_credential.py)</code> -- SMTP credential details

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetSmtpCredentialErrorBody](ahasend/errors/get_smtp_credential_error.py)&#93;</code>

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
<summary><code>def get_smtp_credentials(account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> PaginatedSmtpCredentialsResponse</code></summary>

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
try:
    response = client.smtp_credentials.get_smtp_credentials(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedSmtpCredentialsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSmtpCredentialsErrorBody
```

**Async**

```python
try:
    response = await async_client.smtp_credentials.get_smtp_credentials(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedSmtpCredentialsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSmtpCredentialsErrorBody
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

**OnSuccess**: <code>[PaginatedSmtpCredentialsResponse](ahasend/models/paginated_smtp_credentials_response.py)</code> -- List of SMTP credentials

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetSmtpCredentialsErrorBody](ahasend/errors/get_smtp_credentials_error.py)&#93;</code>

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
<summary><code>def get_bounce_statistics(account_id: UUID, *, from_time: RFC3339DateTime | None = None, to_time: RFC3339DateTime | None = None, sender_domain: str | None = None, recipient_domains: str | None = None, tags: str | None = None, group_by: GroupByOrStr | None = GroupBy.DAY, request_options: RequestOptionsOrDict | None = None) -> BounceStatisticsResponse</code></summary>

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
try:
    response = client.statistics.get_bounce_statistics(
        UUID("00000000-0000-0000-0000-000000000000"), recipient_domains="gmail.com,googlemail.com"
    )
    # TODO: Handle 'response' of type BounceStatisticsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBounceStatisticsErrorBody
```

**Async**

```python
try:
    response = await async_client.statistics.get_bounce_statistics(
        UUID("00000000-0000-0000-0000-000000000000"), recipient_domains="gmail.com,googlemail.com"
    )
    # TODO: Handle 'response' of type BounceStatisticsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBounceStatisticsErrorBody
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

**OnSuccess**: <code>[BounceStatisticsResponse](ahasend/models/bounce_statistics_response.py)</code> -- Bounce statistics

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetBounceStatisticsErrorBody](ahasend/errors/get_bounce_statistics_error.py)&#93;</code>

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
<summary><code>def get_deliverability_statistics(account_id: UUID, *, from_time: RFC3339DateTime | None = None, to_time: RFC3339DateTime | None = None, sender_domain: str | None = None, recipient_domains: str | None = None, tags: str | None = None, group_by: GroupByOrStr | None = GroupBy.DAY, request_options: RequestOptionsOrDict | None = None) -> DeliverabilityStatisticsResponse</code></summary>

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
try:
    response = client.statistics.get_deliverability_statistics(
        UUID("00000000-0000-0000-0000-000000000000"), recipient_domains="gmail.com,googlemail.com"
    )
    # TODO: Handle 'response' of type DeliverabilityStatisticsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDeliverabilityStatisticsErrorBody
```

**Async**

```python
try:
    response = await async_client.statistics.get_deliverability_statistics(
        UUID("00000000-0000-0000-0000-000000000000"), recipient_domains="gmail.com,googlemail.com"
    )
    # TODO: Handle 'response' of type DeliverabilityStatisticsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDeliverabilityStatisticsErrorBody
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

**OnSuccess**: <code>[DeliverabilityStatisticsResponse](ahasend/models/deliverability_statistics_response.py)</code> -- Deliverability statistics

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetDeliverabilityStatisticsErrorBody](ahasend/errors/get_deliverability_statistics_error.py)&#93;</code>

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
<summary><code>def get_delivery_time_statistics(account_id: UUID, *, from_time: RFC3339DateTime | None = None, to_time: RFC3339DateTime | None = None, sender_domain: str | None = None, recipient_domains: str | None = None, tags: str | None = None, group_by: GroupByOrStr | None = GroupBy.DAY, request_options: RequestOptionsOrDict | None = None) -> DeliveryTimeStatisticsResponse</code></summary>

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
try:
    response = client.statistics.get_delivery_time_statistics(
        UUID("00000000-0000-0000-0000-000000000000"), recipient_domains="gmail.com,googlemail.com"
    )
    # TODO: Handle 'response' of type DeliveryTimeStatisticsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDeliveryTimeStatisticsErrorBody
```

**Async**

```python
try:
    response = await async_client.statistics.get_delivery_time_statistics(
        UUID("00000000-0000-0000-0000-000000000000"), recipient_domains="gmail.com,googlemail.com"
    )
    # TODO: Handle 'response' of type DeliveryTimeStatisticsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDeliveryTimeStatisticsErrorBody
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

**OnSuccess**: <code>[DeliveryTimeStatisticsResponse](ahasend/models/delivery_time_statistics_response.py)</code> -- Delivery time statistics

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetDeliveryTimeStatisticsErrorBody](ahasend/errors/get_delivery_time_statistics_error.py)&#93;</code>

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
<summary><code>def create_sub_account(account_id: UUID, body: CreateSubAccountRequest | CreateSubAccountRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> SubAccount</code></summary>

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
try:
    response = client.subaccounts.create_sub_account(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateSubAccountRequest(name="some example string", website="some example string"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type SubAccount
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSubAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.subaccounts.create_sub_account(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateSubAccountRequest(name="some example string", website="some example string"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type SubAccount
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSubAccountErrorBody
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

**OnSuccess**: <code>[SubAccount](ahasend/models/sub_account.py)</code> -- Sub account created successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[CreateSubAccountErrorBody](ahasend/errors/create_sub_account_error.py)&#93;</code>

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
<summary><code>def create_sub_account_api_key(account_id: UUID, sub_account_id: UUID, body: CreateApiKeyRequest | CreateApiKeyRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> V2AccountsSubAccountsApiKeysResponse</code></summary>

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
try:
    response = client.subaccounts.create_sub_account_api_key(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateApiKeyRequest(label="Bootstrap key", scopes=["messages:send:all", "domains:read"]),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type V2AccountsSubAccountsApiKeysResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSubAccountApiKeyErrorBody
```

**Async**

```python
try:
    response = await async_client.subaccounts.create_sub_account_api_key(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateApiKeyRequest(label="Bootstrap key", scopes=["messages:send:all", "domains:read"]),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type V2AccountsSubAccountsApiKeysResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSubAccountApiKeyErrorBody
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

**OnSuccess**: <code>[V2AccountsSubAccountsApiKeysResponse](ahasend/models/v2_accounts_sub_accounts_api_keys_response.py)</code> -- Sub-account API key created successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[CreateSubAccountApiKeyErrorBody](ahasend/errors/create_sub_account_api_key_error.py)&#93;</code>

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
<summary><code>def delete_sub_account(account_id: UUID, sub_account_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> SuccessResponse</code></summary>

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
try:
    response = client.subaccounts.delete_sub_account(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSubAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.subaccounts.delete_sub_account(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSubAccountErrorBody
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

**OnSuccess**: <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Sub account deleted successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[DeleteSubAccountErrorBody](ahasend/errors/delete_sub_account_error.py)&#93;</code>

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
<summary><code>def delete_sub_account_api_key(account_id: UUID, sub_account_id: UUID, key_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> SuccessResponse</code></summary>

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
try:
    response = client.subaccounts.delete_sub_account_api_key(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSubAccountApiKeyErrorBody
```

**Async**

```python
try:
    response = await async_client.subaccounts.delete_sub_account_api_key(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSubAccountApiKeyErrorBody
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

**OnSuccess**: <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Sub-account API key deleted successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[DeleteSubAccountApiKeyErrorBody](ahasend/errors/delete_sub_account_api_key_error.py)&#93;</code>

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
<summary><code>def get_sub_account(account_id: UUID, sub_account_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> SubAccount</code></summary>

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
try:
    response = client.subaccounts.get_sub_account(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SubAccount
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSubAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.subaccounts.get_sub_account(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SubAccount
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSubAccountErrorBody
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

**OnSuccess**: <code>[SubAccount](ahasend/models/sub_account.py)</code> -- Sub account details

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetSubAccountErrorBody](ahasend/errors/get_sub_account_error.py)&#93;</code>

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
<summary><code>def get_sub_account_api_key(account_id: UUID, sub_account_id: UUID, key_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiKey</code></summary>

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
try:
    response = client.subaccounts.get_sub_account_api_key(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
    )
    # TODO: Handle 'response' of type ApiKey
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSubAccountApiKeyErrorBody
```

**Async**

```python
try:
    response = await async_client.subaccounts.get_sub_account_api_key(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
    )
    # TODO: Handle 'response' of type ApiKey
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSubAccountApiKeyErrorBody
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

**OnSuccess**: <code>[ApiKey](ahasend/models/api_key.py)</code> -- Sub-account API key details

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetSubAccountApiKeyErrorBody](ahasend/errors/get_sub_account_api_key_error.py)&#93;</code>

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
<summary><code>def get_sub_accounts_usage(account_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> SubAccountUsageResponse</code></summary>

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
try:
    response = client.subaccounts.get_sub_accounts_usage(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type SubAccountUsageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSubAccountsUsageErrorBody
```

**Async**

```python
try:
    response = await async_client.subaccounts.get_sub_accounts_usage(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type SubAccountUsageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSubAccountsUsageErrorBody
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

**OnSuccess**: <code>[SubAccountUsageResponse](ahasend/models/sub_account_usage_response.py)</code> -- Sub-account usage breakdown

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetSubAccountsUsageErrorBody](ahasend/errors/get_sub_accounts_usage_error.py)&#93;</code>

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
<summary><code>def list_sub_account_api_keys(account_id: UUID, sub_account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> PaginatedApiKeysResponse</code></summary>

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
try:
    response = client.subaccounts.list_sub_account_api_keys(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type PaginatedApiKeysResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSubAccountApiKeysErrorBody
```

**Async**

```python
try:
    response = await async_client.subaccounts.list_sub_account_api_keys(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type PaginatedApiKeysResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSubAccountApiKeysErrorBody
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

**OnSuccess**: <code>[PaginatedApiKeysResponse](ahasend/models/paginated_api_keys_response.py)</code> -- List of sub-account API keys

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[ListSubAccountApiKeysErrorBody](ahasend/errors/list_sub_account_api_keys_error.py)&#93;</code>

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
<summary><code>def list_sub_accounts(account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> PaginatedSubAccountsResponse</code></summary>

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
try:
    response = client.subaccounts.list_sub_accounts(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedSubAccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSubAccountsErrorBody
```

**Async**

```python
try:
    response = await async_client.subaccounts.list_sub_accounts(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedSubAccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSubAccountsErrorBody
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

**OnSuccess**: <code>[PaginatedSubAccountsResponse](ahasend/models/paginated_sub_accounts_response.py)</code> -- List of sub accounts

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[ListSubAccountsErrorBody](ahasend/errors/list_sub_accounts_error.py)&#93;</code>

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
<summary><code>def suspend_sub_account(account_id: UUID, sub_account_id: UUID, body: SuspendSubAccountRequest | SuspendSubAccountRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> SubAccount</code></summary>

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
try:
    response = client.subaccounts.suspend_sub_account(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        SuspendSubAccountRequest(reason="some example string"),
    )
    # TODO: Handle 'response' of type SubAccount
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SuspendSubAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.subaccounts.suspend_sub_account(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        SuspendSubAccountRequest(reason="some example string"),
    )
    # TODO: Handle 'response' of type SubAccount
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SuspendSubAccountErrorBody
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

**OnSuccess**: <code>[SubAccount](ahasend/models/sub_account.py)</code> -- Sub account paused successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[SuspendSubAccountErrorBody](ahasend/errors/suspend_sub_account_error.py)&#93;</code>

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
<summary><code>def unpause_sub_account_domain(account_id: UUID, sub_account_id: UUID, domain: str, *, request_options: RequestOptionsOrDict | None = None) -> Domain</code></summary>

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
try:
    response = client.subaccounts.unpause_sub_account_domain(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000"), "example.com"
    )
    # TODO: Handle 'response' of type Domain
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnpauseSubAccountDomainErrorBody
```

**Async**

```python
try:
    response = await async_client.subaccounts.unpause_sub_account_domain(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000"), "example.com"
    )
    # TODO: Handle 'response' of type Domain
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnpauseSubAccountDomainErrorBody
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

**OnSuccess**: <code>[Domain](ahasend/models/domain.py)</code> -- The domain, with sending not paused

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[UnpauseSubAccountDomainErrorBody](ahasend/errors/unpause_sub_account_domain_error.py)&#93;</code>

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
<summary><code>def unsuspend_sub_account(account_id: UUID, sub_account_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> SubAccount</code></summary>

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
try:
    response = client.subaccounts.unsuspend_sub_account(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SubAccount
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnsuspendSubAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.subaccounts.unsuspend_sub_account(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SubAccount
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnsuspendSubAccountErrorBody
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

**OnSuccess**: <code>[SubAccount](ahasend/models/sub_account.py)</code> -- Sub account resumed successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[UnsuspendSubAccountErrorBody](ahasend/errors/unsuspend_sub_account_error.py)&#93;</code>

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
<summary><code>def update_sub_account(account_id: UUID, sub_account_id: UUID, body: UpdateSubAccountRequestUpdateSubAccountAnyOf | UpdateSubAccountRequestUpdateSubAccountAnyOfDict, *, request_options: RequestOptionsOrDict | None = None) -> SubAccount</code></summary>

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
try:
    response = client.subaccounts.update_sub_account(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UpdateSubAccountRequest(name="some example string"),
    )
    # TODO: Handle 'response' of type SubAccount
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSubAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.subaccounts.update_sub_account(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UpdateSubAccountRequest(name="some example string"),
    )
    # TODO: Handle 'response' of type SubAccount
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSubAccountErrorBody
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

**OnSuccess**: <code>[SubAccount](ahasend/models/sub_account.py)</code> -- Sub account updated successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[UpdateSubAccountErrorBody](ahasend/errors/update_sub_account_error.py)&#93;</code>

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
<summary><code>def update_sub_account_api_key(account_id: UUID, sub_account_id: UUID, key_id: UUID, body: UpdateApiKeyRequestUpdateApiKeyAnyOf | UpdateApiKeyRequestUpdateApiKeyAnyOfDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiKey</code></summary>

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
try:
    response = client.subaccounts.update_sub_account_api_key(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UpdateApiKeyRequest(label="Updated bootstrap key"),
    )
    # TODO: Handle 'response' of type ApiKey
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSubAccountApiKeyErrorBody
```

**Async**

```python
try:
    response = await async_client.subaccounts.update_sub_account_api_key(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UpdateApiKeyRequest(label="Updated bootstrap key"),
    )
    # TODO: Handle 'response' of type ApiKey
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSubAccountApiKeyErrorBody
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

**OnSuccess**: <code>[ApiKey](ahasend/models/api_key.py)</code> -- Sub-account API key updated successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[UpdateSubAccountApiKeyErrorBody](ahasend/errors/update_sub_account_api_key_error.py)&#93;</code>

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
<summary><code>def create_suppression(account_id: UUID, body: CreateSuppressionRequest | CreateSuppressionRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateSuppressionResponse</code></summary>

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
try:
    response = client.suppressions.create_suppression(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateSuppressionRequest(
            email="user@example.com", expires_at=datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc)
        ),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type CreateSuppressionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSuppressionErrorBody
```

**Async**

```python
try:
    response = await async_client.suppressions.create_suppression(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateSuppressionRequest(
            email="user@example.com", expires_at=datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc)
        ),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type CreateSuppressionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSuppressionErrorBody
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

**OnSuccess**: <code>[CreateSuppressionResponse](ahasend/models/create_suppression_response.py)</code> -- Suppression created successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[CreateSuppressionErrorBody](ahasend/errors/create_suppression_error.py)&#93;</code>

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
<summary><code>def delete_all_suppressions(account_id: UUID, *, domain: str | None = None, request_options: RequestOptionsOrDict | None = None) -> SuccessResponse</code></summary>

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
try:
    response = client.suppressions.delete_all_suppressions(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAllSuppressionsErrorBody
```

**Async**

```python
try:
    response = await async_client.suppressions.delete_all_suppressions(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAllSuppressionsErrorBody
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

**OnSuccess**: <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Suppressions deleted successfully, protected ones kept

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[DeleteAllSuppressionsErrorBody](ahasend/errors/delete_all_suppressions_error.py)&#93;</code>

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
<summary><code>def delete_suppression(account_id: UUID, email: EmailStr, *, domain: str | None = None, request_options: RequestOptionsOrDict | None = None) -> SuccessResponse</code></summary>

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
try:
    response = client.suppressions.delete_suppression(UUID("00000000-0000-0000-0000-000000000000"), "user@example.com")
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSuppressionErrorBody
```

**Async**

```python
try:
    response = await async_client.suppressions.delete_suppression(
        UUID("00000000-0000-0000-0000-000000000000"), "user@example.com"
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSuppressionErrorBody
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

**OnSuccess**: <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Suppression deleted successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[DeleteSuppressionErrorBody](ahasend/errors/delete_suppression_error.py)&#93;</code>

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
<summary><code>def get_suppressions(account_id: UUID, *, domain: str | None = None, email: EmailStr | None = None, from_time: RFC3339DateTime | None = None, to_time: RFC3339DateTime | None = None, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> PaginatedSuppressionsResponse</code></summary>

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
try:
    response = client.suppressions.get_suppressions(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedSuppressionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSuppressionsErrorBody
```

**Async**

```python
try:
    response = await async_client.suppressions.get_suppressions(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedSuppressionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSuppressionsErrorBody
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

**OnSuccess**: <code>[PaginatedSuppressionsResponse](ahasend/models/paginated_suppressions_response.py)</code> -- List of suppressions

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetSuppressionsErrorBody](ahasend/errors/get_suppressions_error.py)&#93;</code>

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
<summary><code>def create_template(account_id: UUID, body: CreateTemplateRequest | CreateTemplateRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> Template</code></summary>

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
try:
    response = client.templates.create_template(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateTemplateRequest(name="some example string"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type Template
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.templates.create_template(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateTemplateRequest(name="some example string"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type Template
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTemplateErrorBody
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

**OnSuccess**: <code>[Template](ahasend/models/template.py)</code> -- Template created. The Template object is the published copy; `has_draft` says whether the request left a draft.

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[CreateTemplateErrorBody](ahasend/errors/create_template_error.py)&#93;</code>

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
<summary><code>def delete_template(account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> SuccessResponse</code></summary>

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
try:
    response = client.templates.delete_template(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.templates.delete_template(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTemplateErrorBody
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

**OnSuccess**: <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Template deleted

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[DeleteTemplateErrorBody](ahasend/errors/delete_template_error.py)&#93;</code>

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
<summary><code>def discard_template_draft(account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> Template</code></summary>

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
try:
    response = client.templates.discard_template_draft(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type Template
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DiscardTemplateDraftErrorBody
```

**Async**

```python
try:
    response = await async_client.templates.discard_template_draft(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type Template
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DiscardTemplateDraftErrorBody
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

**OnSuccess**: <code>[Template](ahasend/models/template.py)</code> -- The template, with `has_draft` false

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[DiscardTemplateDraftErrorBody](ahasend/errors/discard_template_draft_error.py)&#93;</code>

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
<summary><code>def get_template(account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> Template</code></summary>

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
try:
    response = client.templates.get_template(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type Template
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.templates.get_template(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type Template
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTemplateErrorBody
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

**OnSuccess**: <code>[Template](ahasend/models/template.py)</code> -- Template

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetTemplateErrorBody](ahasend/errors/get_template_error.py)&#93;</code>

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
<summary><code>def get_template_draft(account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> TemplateDraft</code></summary>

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
try:
    response = client.templates.get_template_draft(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type TemplateDraft
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTemplateDraftErrorBody
```

**Async**

```python
try:
    response = await async_client.templates.get_template_draft(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type TemplateDraft
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTemplateDraftErrorBody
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

**OnSuccess**: <code>[TemplateDraft](ahasend/models/template_draft.py)</code> -- Template draft

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetTemplateDraftErrorBody](ahasend/errors/get_template_draft_error.py)&#93;</code>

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
<summary><code>def get_template_version(account_id: UUID, template_id: UUID, version_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> TemplateVersionDetail</code></summary>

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
try:
    response = client.templates.get_template_version(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
    )
    # TODO: Handle 'response' of type TemplateVersionDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTemplateVersionErrorBody
```

**Async**

```python
try:
    response = await async_client.templates.get_template_version(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
    )
    # TODO: Handle 'response' of type TemplateVersionDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTemplateVersionErrorBody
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

**OnSuccess**: <code>[TemplateVersionDetail](ahasend/models/template_version_detail.py)</code> -- Template version

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetTemplateVersionErrorBody](ahasend/errors/get_template_version_error.py)&#93;</code>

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
<summary><code>def list_template_versions(account_id: UUID, template_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> TemplateVersionsResponse</code></summary>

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
try:
    response = client.templates.list_template_versions(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type TemplateVersionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTemplateVersionsErrorBody
```

**Async**

```python
try:
    response = await async_client.templates.list_template_versions(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type TemplateVersionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTemplateVersionsErrorBody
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

**OnSuccess**: <code>[TemplateVersionsResponse](ahasend/models/template_versions_response.py)</code> -- Template versions

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[ListTemplateVersionsErrorBody](ahasend/errors/list_template_versions_error.py)&#93;</code>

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
<summary><code>def list_templates(account_id: UUID, *, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> PaginatedTemplatesResponse</code></summary>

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
try:
    response = client.templates.list_templates(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedTemplatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTemplatesErrorBody
```

**Async**

```python
try:
    response = await async_client.templates.list_templates(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedTemplatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTemplatesErrorBody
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

**OnSuccess**: <code>[PaginatedTemplatesResponse](ahasend/models/paginated_templates_response.py)</code> -- Paginated templates

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[ListTemplatesErrorBody](ahasend/errors/list_templates_error.py)&#93;</code>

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
<summary><code>def publish_template(account_id: UUID, template_id: UUID, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> Template</code></summary>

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
try:
    response = client.templates.publish_template(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type Template
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PublishTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.templates.publish_template(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type Template
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PublishTemplateErrorBody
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

**OnSuccess**: <code>[Template](ahasend/models/template.py)</code> -- Template published

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[PublishTemplateErrorBody](ahasend/errors/publish_template_error.py)&#93;</code>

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
<summary><code>def restore_template_version(account_id: UUID, template_id: UUID, version_id: UUID, *, idempotency_key: str | None = None, body: RestoreTemplateVersionRequest | RestoreTemplateVersionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Template</code></summary>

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
try:
    response = client.templates.restore_template_version(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type Template
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RestoreTemplateVersionErrorBody
```

**Async**

```python
try:
    response = await async_client.templates.restore_template_version(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type Template
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RestoreTemplateVersionErrorBody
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

**OnSuccess**: <code>[Template](ahasend/models/template.py)</code> -- Version restored. The Template object is the published copy; `has_draft` says whether a draft is left.

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[RestoreTemplateVersionErrorBody](ahasend/errors/restore_template_version_error.py)&#93;</code>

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
<summary><code>def update_template(account_id: UUID, template_id: UUID, body: UpdateTemplateRequest | UpdateTemplateRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> Template</code></summary>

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
try:
    response = client.templates.update_template(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UpdateTemplateRequest(),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type Template
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.templates.update_template(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UpdateTemplateRequest(),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type Template
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateTemplateErrorBody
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

**OnSuccess**: <code>[Template](ahasend/models/template.py)</code> -- Template updated. The Template object is the published copy; `has_draft` says whether a draft is left.

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[UpdateTemplateErrorBody](ahasend/errors/update_template_error.py)&#93;</code>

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
<summary><code>def ping(*, request_options: RequestOptionsOrDict | None = None) -> SuccessResponse</code></summary>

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
try:
    response = client.utility.ping()
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PingErrorBody
```

**Async**

```python
try:
    response = await async_client.utility.ping()
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PingErrorBody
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

**OnSuccess**: <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Pong response

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[PingErrorBody](ahasend/errors/ping_error.py)&#93;</code>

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
<summary><code>def create_webhook(account_id: UUID, body: CreateWebhookRequest | CreateWebhookRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> CreatedWebhook</code></summary>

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
try:
    response = client.webhooks_api.create_webhook(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateWebhookRequest(
            name="some example string", url="https://example.com", scope=ScopeAhaSendApiV2WebhooksApi.GLOBAL
        ),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type CreatedWebhook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateWebhookErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_api.create_webhook(
        UUID("00000000-0000-0000-0000-000000000000"),
        CreateWebhookRequest(
            name="some example string", url="https://example.com", scope=ScopeAhaSendApiV2WebhooksApi.GLOBAL
        ),
        idempotency_key="user-12345-create-domain-20240101",
    )
    # TODO: Handle 'response' of type CreatedWebhook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateWebhookErrorBody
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

**OnSuccess**: <code>[CreatedWebhook](ahasend/models/created_webhook.py)</code> -- Webhook created successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[CreateWebhookErrorBody](ahasend/errors/create_webhook_error.py)&#93;</code>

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
<summary><code>def delete_webhook(account_id: UUID, webhook_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> SuccessResponse</code></summary>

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
try:
    response = client.webhooks_api.delete_webhook(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteWebhookErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_api.delete_webhook(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type SuccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteWebhookErrorBody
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

**OnSuccess**: <code>[SuccessResponse](ahasend/models/success_response.py)</code> -- Webhook deleted successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[DeleteWebhookErrorBody](ahasend/errors/delete_webhook_error.py)&#93;</code>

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
<summary><code>def get_webhook(account_id: UUID, webhook_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> Webhook</code></summary>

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
try:
    response = client.webhooks_api.get_webhook(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type Webhook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWebhookErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_api.get_webhook(
        UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type Webhook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWebhookErrorBody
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

**OnSuccess**: <code>[Webhook](ahasend/models/webhook.py)</code> -- Webhook details

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetWebhookErrorBody](ahasend/errors/get_webhook_error.py)&#93;</code>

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
<summary><code>def get_webhooks(account_id: UUID, *, enabled: bool | None = None, on_reception: bool | None = None, on_delivered: bool | None = None, on_transient_error: bool | None = None, on_failed: bool | None = None, on_bounced: bool | None = None, on_suppressed: bool | None = None, on_opened: bool | None = None, on_clicked: bool | None = None, on_suppression_created: bool | None = None, on_dns_error: bool | None = None, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> PaginatedWebhooksResponse</code></summary>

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
try:
    response = client.webhooks_api.get_webhooks(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedWebhooksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWebhooksErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_api.get_webhooks(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type PaginatedWebhooksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWebhooksErrorBody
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

**OnSuccess**: <code>[PaginatedWebhooksResponse](ahasend/models/paginated_webhooks_response.py)</code> -- List of webhooks

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[GetWebhooksErrorBody](ahasend/errors/get_webhooks_error.py)&#93;</code>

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
<summary><code>def update_webhook(account_id: UUID, webhook_id: UUID, body: UpdateWebhookRequest | UpdateWebhookRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> Webhook</code></summary>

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
try:
    response = client.webhooks_api.update_webhook(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UpdateWebhookRequest(),
    )
    # TODO: Handle 'response' of type Webhook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateWebhookErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_api.update_webhook(
        UUID("00000000-0000-0000-0000-000000000000"),
        UUID("00000000-0000-0000-0000-000000000000"),
        UpdateWebhookRequest(),
    )
    # TODO: Handle 'response' of type Webhook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateWebhookErrorBody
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

**OnSuccess**: <code>[Webhook](ahasend/models/webhook.py)</code> -- Webhook updated successfully

**OnError**: <code>[ApiError](ahasend/core/exceptions.py)&#91;[UpdateWebhookErrorBody](ahasend/errors/update_webhook_error.py)&#93;</code>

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

