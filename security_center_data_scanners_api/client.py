from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType
from uuid import UUID, uuid4

from typing_extensions import Self

from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseSecurityCenterDataScannersApiClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    ApiResult,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    SecuredRawResponse,
    UnconfiguredAuthScheme,
    empty_response,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from .models.data_scanner import DataScanner, DataScannerDict
from .models.data_scanner_list import DataScannerList
from .server.server import Server
from .server.server_config import ServerConfigOrDict


class SecurityCenterDataScannersApiClient(BaseSecurityCenterDataScannersApiClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        azure_auth: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "SecurityCenterDataScannersApiClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if azure_auth is None:
            azure_auth = os.environ.get("SECURITY_CENTER_DATA_SCANNERS_API_AZURE_AUTH", "").strip() or None
        self._auth = AuthSchemes(
            azure_auth=(
                ApiKeyHeaderScheme("Authorization", azure_auth)
                if azure_auth is not None
                else UnconfiguredAuthScheme("azure_auth")
            ),
        )

    @cached_property
    def with_raw_response(self) -> ApiWithRawResponse:
        return ApiWithRawResponse(self._raw_client, self._server, self._auth)

    def data_scanners_create_or_update(
        self,
        scope_id: str,
        scanner_name: str,
        api_version: str,
        body: DataScanner | DataScannerDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DataScanner:
        """Creates or updates a data scanner resource for the specified scope.

        Args:
            scope_id: The scope of the data scanner. Valid scopes are a subscription (format:
                'subscriptions/{subscriptionId}') or a resource group (format:
                'subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}').
            scanner_name: The name of the data scanner.
            api_version: The API version to use for this operation.
            body: The data scanner resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Resource 'DataScanner' update operation succeeded

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self.with_raw_response.data_scanners_create_or_update(
                scope_id, scanner_name, api_version, body, request_options=request_options
            ),
        )

    def data_scanners_delete(
        self, scope_id: str, scanner_name: str, api_version: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a data scanner resource for the specified scope.

        Args:
            scope_id: The scope of the data scanner. Valid scopes are a subscription (format:
                'subscriptions/{subscriptionId}') or a resource group (format:
                'subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}').
            scanner_name: The name of the data scanner.
            api_version: The API version to use for this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Resource deleted successfully.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self.with_raw_response.data_scanners_delete(
                scope_id, scanner_name, api_version, request_options=request_options
            ),
        )

    def data_scanners_get(
        self, scope_id: str, scanner_name: str, api_version: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DataScanner:
        """Gets a data scanner resource for the specified scope.

        Args:
            scope_id: The scope of the data scanner. Valid scopes are a subscription (format:
                'subscriptions/{subscriptionId}') or a resource group (format:
                'subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}').
            scanner_name: The name of the data scanner.
            api_version: The API version to use for this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Azure operation completed successfully.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self.with_raw_response.data_scanners_get(
                scope_id, scanner_name, api_version, request_options=request_options
            ),
        )

    def data_scanners_list(
        self, scope_id: str, api_version: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DataScannerList:
        """Lists all data scanner resources for the specified scope.

        Args:
            scope_id: The scope of the data scanner. Valid scopes are a subscription (format:
                'subscriptions/{subscriptionId}') or a resource group (format:
                'subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}').
            api_version: The API version to use for this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Azure operation completed successfully.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self.with_raw_response.data_scanners_list(scope_id, api_version, request_options=request_options))

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


class ApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def data_scanners_create_or_update(
        self,
        scope_id: str,
        scanner_name: str,
        api_version: str,
        body: DataScanner | DataScannerDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DataScanner, RawError]:
        """Creates or updates a data scanner resource for the specified scope.

        Args:
            scope_id: The scope of the data scanner. Valid scopes are a subscription (format:
                'subscriptions/{subscriptionId}') or a resource group (format:
                'subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}').
            scanner_name: The name of the data scanner.
            api_version: The API version to use for this operation.
            body: The data scanner resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/{scopeId}/providers/Microsoft.Security/dataScanners/{scannerName}"),
            path_params=[param[str]("scopeId", scope_id), param[str]("scannerName", scanner_name)],
            query_params=[param[str]("api-version", api_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataScanner | DataScannerDict](body),
            auth_scheme=self._auth.azure_auth,
            decoder=json_decoder[DataScanner],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def data_scanners_delete(
        self, scope_id: str, scanner_name: str, api_version: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Deletes a data scanner resource for the specified scope.

        Args:
            scope_id: The scope of the data scanner. Valid scopes are a subscription (format:
                'subscriptions/{subscriptionId}') or a resource group (format:
                'subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}').
            scanner_name: The name of the data scanner.
            api_version: The API version to use for this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/{scopeId}/providers/Microsoft.Security/dataScanners/{scannerName}"),
            path_params=[param[str]("scopeId", scope_id), param[str]("scannerName", scanner_name)],
            query_params=[param[str]("api-version", api_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.azure_auth,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def data_scanners_get(
        self, scope_id: str, scanner_name: str, api_version: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DataScanner, RawError]:
        """Gets a data scanner resource for the specified scope.

        Args:
            scope_id: The scope of the data scanner. Valid scopes are a subscription (format:
                'subscriptions/{subscriptionId}') or a resource group (format:
                'subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}').
            scanner_name: The name of the data scanner.
            api_version: The API version to use for this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/{scopeId}/providers/Microsoft.Security/dataScanners/{scannerName}"),
            path_params=[param[str]("scopeId", scope_id), param[str]("scannerName", scanner_name)],
            query_params=[param[str]("api-version", api_version)],
            auth_scheme=self._auth.azure_auth,
            decoder=json_decoder[DataScanner],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def data_scanners_list(
        self, scope_id: str, api_version: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DataScannerList, RawError]:
        """Lists all data scanner resources for the specified scope.

        Args:
            scope_id: The scope of the data scanner. Valid scopes are a subscription (format:
                'subscriptions/{subscriptionId}') or a resource group (format:
                'subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}').
            api_version: The API version to use for this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/{scopeId}/providers/Microsoft.Security/dataScanners"),
            path_params=[param[str]("scopeId", scope_id)],
            query_params=[param[str]("api-version", api_version)],
            auth_scheme=self._auth.azure_auth,
            decoder=json_decoder[DataScannerList],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


Client = SecurityCenterDataScannersApiClient
