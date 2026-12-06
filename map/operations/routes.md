<!-- Generated file — do not edit; regenerated with the SDK. -->

# Routes — operations

Accessor: `client.routes` · Source: `ahasend/apis/routes.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.routes.create_route

- **Route**: `POST /v2/accounts/{account_id}/routes`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def create_route(account_id: UUID, body: CreateRouteRequest | CreateRouteRequestDict, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `body`
- **Params**: `account_id` — path · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `CreatedRoute`
- **Returns (raw)**: `ApiResult[CreatedRoute, CreateRouteErrorBody]`
- **Error**: `CreateRouteErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 409, 422, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateRouteRequest` | `ahasend/models/create_route_request.py` |
| `CreateRouteRequestDict` | `ahasend/models/create_route_request.py` |
| `CreatedRoute` | `ahasend/models/created_route.py` |
| `CreateRouteErrorBody` | `ahasend/errors/create_route_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.routes.delete_route

- **Route**: `DELETE /v2/accounts/{account_id}/routes/{route_id}`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def delete_route(account_id: UUID, route_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `route_id`
- **Params**: `account_id` — path · `route_id` — path
- **Returns (parsed)**: `SuccessResponse`
- **Returns (raw)**: `ApiResult[SuccessResponse, DeleteRouteErrorBody]`
- **Error**: `DeleteRouteErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuccessResponse` | `ahasend/models/success_response.py` |
| `DeleteRouteErrorBody` | `ahasend/errors/delete_route_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.routes.get_route

- **Route**: `GET /v2/accounts/{account_id}/routes/{route_id}`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_route(account_id: UUID, route_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `route_id`
- **Params**: `account_id` — path · `route_id` — path
- **Returns (parsed)**: `Route`
- **Returns (raw)**: `ApiResult[Route, GetRouteErrorBody]`
- **Error**: `GetRouteErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Route` | `ahasend/models/route.py` |
| `GetRouteErrorBody` | `ahasend/errors/get_route_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.routes.get_routes

- **Route**: `GET /v2/accounts/{account_id}/routes`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_routes(account_id: UUID, *, domain: str | None = None, limit: int | None = 100, after: str | None = None, before: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path · `domain` — query · `limit` — query · `after` — query · `before` — query
- **Returns (parsed)**: `PaginatedRoutesResponse`
- **Returns (raw)**: `ApiResult[PaginatedRoutesResponse, GetRoutesErrorBody]`
- **Error**: `GetRoutesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaginatedRoutesResponse` | `ahasend/models/paginated_routes_response.py` |
| `GetRoutesErrorBody` | `ahasend/errors/get_routes_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

### client.routes.update_route

- **Route**: `PUT /v2/accounts/{account_id}/routes/{route_id}`
- **Auth**: `bearer_auth` OR `bearer_auth`
- **Server**: `default`
- **Signature**: `def update_route(account_id: UUID, route_id: UUID, body: UpdateRouteRequest | UpdateRouteRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `route_id`, `body`
- **Params**: `account_id` — path · `route_id` — path · `body` — JSON body
- **Returns (parsed)**: `Route`
- **Returns (raw)**: `ApiResult[Route, UpdateRouteErrorBody]`
- **Error**: `UpdateRouteErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateRouteRequest` | `ahasend/models/update_route_request.py` |
| `UpdateRouteRequestDict` | `ahasend/models/update_route_request.py` |
| `Route` | `ahasend/models/route.py` |
| `UpdateRouteErrorBody` | `ahasend/errors/update_route_error.py` |
| `ErrorResponse` | `ahasend/models/error_response.py` |

