# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [SecurityCenterDataScannersApiClient](security_center_data_scanners_api/client.py)

<details>
<summary><code>def data_scanners_create_or_update(scope_id: str, scanner_name: str, api_version: str, body: DataScanner | DataScannerDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DataScanner, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a data scanner resource for the specified scope.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.data_scanners_create_or_update(
    "some example string", "some example string", "some example string", DataScanner()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DataScanner
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.with_raw_response.data_scanners_create_or_update(
    "some example string", "some example string", "some example string", DataScanner()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DataScanner
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>scope_id</code> | <code>str</code> | The scope of the data scanner. Valid scopes are a subscription (format: 'subscriptions/{subscriptionId}') or a resource group (format: 'subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}'). |
| <code>scanner_name</code> | <code>str</code> | The name of the data scanner. |
| <code>api_version</code> | <code>str</code> | The API version to use for this operation. |
| <code>body</code> | <code>[DataScanner](security_center_data_scanners_api/models/data_scanner.py) \| [DataScannerDict](security_center_data_scanners_api/models/data_scanner.py)</code> | The data scanner resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](security_center_data_scanners_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](security_center_data_scanners_api/core/results.py)&#91;[DataScanner](security_center_data_scanners_api/models/data_scanner.py), [RawError](security_center_data_scanners_api/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[DataScanner](security_center_data_scanners_api/models/data_scanner.py)</code> -- Resource 'DataScanner' update operation succeeded

**On `Failure`**: `error` is <code>[RawError](security_center_data_scanners_api/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def data_scanners_delete(scope_id: str, scanner_name: str, api_version: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a data scanner resource for the specified scope.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.data_scanners_delete(
    "some example string", "some example string", "some example string"
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.with_raw_response.data_scanners_delete(
    "some example string", "some example string", "some example string"
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>scope_id</code> | <code>str</code> | The scope of the data scanner. Valid scopes are a subscription (format: 'subscriptions/{subscriptionId}') or a resource group (format: 'subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}'). |
| <code>scanner_name</code> | <code>str</code> | The name of the data scanner. |
| <code>api_version</code> | <code>str</code> | The API version to use for this operation. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](security_center_data_scanners_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](security_center_data_scanners_api/core/results.py)&#91;None, [RawError](security_center_data_scanners_api/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](security_center_data_scanners_api/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def data_scanners_get(scope_id: str, scanner_name: str, api_version: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DataScanner, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a data scanner resource for the specified scope.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.data_scanners_get("some example string", "some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DataScanner
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.with_raw_response.data_scanners_get(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DataScanner
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>scope_id</code> | <code>str</code> | The scope of the data scanner. Valid scopes are a subscription (format: 'subscriptions/{subscriptionId}') or a resource group (format: 'subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}'). |
| <code>scanner_name</code> | <code>str</code> | The name of the data scanner. |
| <code>api_version</code> | <code>str</code> | The API version to use for this operation. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](security_center_data_scanners_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](security_center_data_scanners_api/core/results.py)&#91;[DataScanner](security_center_data_scanners_api/models/data_scanner.py), [RawError](security_center_data_scanners_api/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[DataScanner](security_center_data_scanners_api/models/data_scanner.py)</code> -- Azure operation completed successfully.

**On `Failure`**: `error` is <code>[RawError](security_center_data_scanners_api/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def data_scanners_list(scope_id: str, api_version: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DataScannerList, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all data scanner resources for the specified scope.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.data_scanners_list("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DataScannerList
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.with_raw_response.data_scanners_list("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DataScannerList
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>scope_id</code> | <code>str</code> | The scope of the data scanner. Valid scopes are a subscription (format: 'subscriptions/{subscriptionId}') or a resource group (format: 'subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}'). |
| <code>api_version</code> | <code>str</code> | The API version to use for this operation. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](security_center_data_scanners_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](security_center_data_scanners_api/core/results.py)&#91;[DataScannerList](security_center_data_scanners_api/models/data_scanner_list.py), [RawError](security_center_data_scanners_api/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[DataScannerList](security_center_data_scanners_api/models/data_scanner_list.py)</code> -- Azure operation completed successfully.

**On `Failure`**: `error` is <code>[RawError](security_center_data_scanners_api/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

