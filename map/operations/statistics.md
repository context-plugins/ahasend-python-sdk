<!-- Generated file — do not edit; regenerated with the SDK. -->

# Statistics — operations

Accessor: `client.statistics` · Source: `ahasend/apis/statistics.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.statistics.get_bounce_statistics

- **Route**: `GET /v2/accounts/{account_id}/statistics/transactional/bounce`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_bounce_statistics(account_id: UUID, *, from_time: RFC3339DateTime | None = None, to_time: RFC3339DateTime | None = None, sender_domain: str | None = None, recipient_domains: str | None = None, tags: str | None = None, group_by: GroupByOrStr | None = GroupBy.DAY, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path · `from_time` — query · `to_time` — query · `sender_domain` — query · `recipient_domains` — query · `tags` — query · `group_by` — query
- **Returns (parsed)**: `BounceStatisticsResponse`
- **Returns (raw)**: `ApiResult[BounceStatisticsResponse, GetBounceStatisticsErrorBody]`
- **Error**: `GetBounceStatisticsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupByOrStr` | `ahasend/models/enums/group_by.py` |
| `BounceStatisticsResponse` | `ahasend/models/bounce_statistics_response.py` |
| `GetBounceStatisticsErrorBody` | `ahasend/errors/get_bounce_statistics_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.statistics.get_deliverability_statistics

- **Route**: `GET /v2/accounts/{account_id}/statistics/transactional/deliverability`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_deliverability_statistics(account_id: UUID, *, from_time: RFC3339DateTime | None = None, to_time: RFC3339DateTime | None = None, sender_domain: str | None = None, recipient_domains: str | None = None, tags: str | None = None, group_by: GroupByOrStr | None = GroupBy.DAY, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path · `from_time` — query · `to_time` — query · `sender_domain` — query · `recipient_domains` — query · `tags` — query · `group_by` — query
- **Returns (parsed)**: `DeliverabilityStatisticsResponse`
- **Returns (raw)**: `ApiResult[DeliverabilityStatisticsResponse, GetDeliverabilityStatisticsErrorBody]`
- **Error**: `GetDeliverabilityStatisticsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupByOrStr` | `ahasend/models/enums/group_by.py` |
| `DeliverabilityStatisticsResponse` | `ahasend/models/deliverability_statistics_response.py` |
| `GetDeliverabilityStatisticsErrorBody` | `ahasend/errors/get_deliverability_statistics_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.statistics.get_delivery_time_statistics

- **Route**: `GET /v2/accounts/{account_id}/statistics/transactional/delivery-time`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_delivery_time_statistics(account_id: UUID, *, from_time: RFC3339DateTime | None = None, to_time: RFC3339DateTime | None = None, sender_domain: str | None = None, recipient_domains: str | None = None, tags: str | None = None, group_by: GroupByOrStr | None = GroupBy.DAY, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path · `from_time` — query · `to_time` — query · `sender_domain` — query · `recipient_domains` — query · `tags` — query · `group_by` — query
- **Returns (parsed)**: `DeliveryTimeStatisticsResponse`
- **Returns (raw)**: `ApiResult[DeliveryTimeStatisticsResponse, GetDeliveryTimeStatisticsErrorBody]`
- **Error**: `GetDeliveryTimeStatisticsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupByOrStr` | `ahasend/models/enums/group_by.py` |
| `DeliveryTimeStatisticsResponse` | `ahasend/models/delivery_time_statistics_response.py` |
| `GetDeliveryTimeStatisticsErrorBody` | `ahasend/errors/get_delivery_time_statistics_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

