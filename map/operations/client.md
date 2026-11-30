<!-- Generated file — do not edit; regenerated with the SDK. -->

# Client — operations

Accessor: `client` · Source: `security_center_data_scanners_api/client.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.data_scanners_create_or_update

- **Route**: `PUT /{scopeId}/providers/Microsoft.Security/dataScanners/{scannerName}`
- **Auth**: `azure_auth`
- **Server**: `default`
- **Signature**: `def data_scanners_create_or_update(scope_id: str, scanner_name: str, api_version: str, body: DataScanner | DataScannerDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `scope_id`, `scanner_name`, `api_version`, `body`
- **Params**: `scope_id` — path `scopeId` · `scanner_name` — path `scannerName` · `api_version` — query `api-version` · `body` — JSON body
- **Returns (parsed)**: `DataScanner`
- **Returns (raw)**: `ApiResult[DataScanner, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `DataScanner` | `security_center_data_scanners_api/models/data_scanner.py` |
| `DataScannerDict` | `security_center_data_scanners_api/models/data_scanner.py` |

### client.data_scanners_delete

- **Route**: `DELETE /{scopeId}/providers/Microsoft.Security/dataScanners/{scannerName}`
- **Auth**: `azure_auth`
- **Server**: `default`
- **Signature**: `def data_scanners_delete(scope_id: str, scanner_name: str, api_version: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `scope_id`, `scanner_name`, `api_version`
- **Params**: `scope_id` — path `scopeId` · `scanner_name` — path `scannerName` · `api_version` — query `api-version`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

### client.data_scanners_get

- **Route**: `GET /{scopeId}/providers/Microsoft.Security/dataScanners/{scannerName}`
- **Auth**: `azure_auth`
- **Server**: `default`
- **Signature**: `def data_scanners_get(scope_id: str, scanner_name: str, api_version: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `scope_id`, `scanner_name`, `api_version`
- **Params**: `scope_id` — path `scopeId` · `scanner_name` — path `scannerName` · `api_version` — query `api-version`
- **Returns (parsed)**: `DataScanner`
- **Returns (raw)**: `ApiResult[DataScanner, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `DataScanner` | `security_center_data_scanners_api/models/data_scanner.py` |

### client.data_scanners_list

- **Route**: `GET /{scopeId}/providers/Microsoft.Security/dataScanners`
- **Auth**: `azure_auth`
- **Server**: `default`
- **Signature**: `def data_scanners_list(scope_id: str, api_version: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `scope_id`, `api_version`
- **Params**: `scope_id` — path `scopeId` · `api_version` — query `api-version`
- **Returns (parsed)**: `DataScannerList`
- **Returns (raw)**: `ApiResult[DataScannerList, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `DataScannerList` | `security_center_data_scanners_api/models/data_scanner_list.py` |

