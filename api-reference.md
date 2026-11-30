# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [SecurityCenterDataScannersApiClient](security_center_data_scanners_api/client.py)

<details>
<summary><code>def data_scanners_create_or_update(scope_id: str, scanner_name: str, api_version: str, body: DataScanner | DataScannerDict, *, request_options: RequestOptionsOrDict | None = None) -> DataScanner</code></summary>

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
try:
    response = client.data_scanners_create_or_update(
        "some example string", "some example string", "some example string", DataScanner()
    )
    # TODO: Handle 'response' of type DataScanner
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.data_scanners_create_or_update(
        "some example string", "some example string", "some example string", DataScanner()
    )
    # TODO: Handle 'response' of type DataScanner
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: <code>[DataScanner](security_center_data_scanners_api/models/data_scanner.py)</code> -- Resource 'DataScanner' update operation succeeded

**OnError**: <code>[ApiError](security_center_data_scanners_api/core/exceptions.py)&#91;[RawError](security_center_data_scanners_api/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def data_scanners_delete(scope_id: str, scanner_name: str, api_version: str, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.data_scanners_delete("some example string", "some example string", "some example string")
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.data_scanners_delete("some example string", "some example string", "some example string")
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](security_center_data_scanners_api/core/exceptions.py)&#91;[RawError](security_center_data_scanners_api/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def data_scanners_get(scope_id: str, scanner_name: str, api_version: str, *, request_options: RequestOptionsOrDict | None = None) -> DataScanner</code></summary>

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
try:
    response = client.data_scanners_get("some example string", "some example string", "some example string")
    # TODO: Handle 'response' of type DataScanner
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.data_scanners_get("some example string", "some example string", "some example string")
    # TODO: Handle 'response' of type DataScanner
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: <code>[DataScanner](security_center_data_scanners_api/models/data_scanner.py)</code> -- Azure operation completed successfully.

**OnError**: <code>[ApiError](security_center_data_scanners_api/core/exceptions.py)&#91;[RawError](security_center_data_scanners_api/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def data_scanners_list(scope_id: str, api_version: str, *, request_options: RequestOptionsOrDict | None = None) -> DataScannerList</code></summary>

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
try:
    response = client.data_scanners_list("some example string", "some example string")
    # TODO: Handle 'response' of type DataScannerList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.data_scanners_list("some example string", "some example string")
    # TODO: Handle 'response' of type DataScannerList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: <code>[DataScannerList](security_center_data_scanners_api/models/data_scanner_list.py)</code> -- Azure operation completed successfully.

**OnError**: <code>[ApiError](security_center_data_scanners_api/core/exceptions.py)&#91;[RawError](security_center_data_scanners_api/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

