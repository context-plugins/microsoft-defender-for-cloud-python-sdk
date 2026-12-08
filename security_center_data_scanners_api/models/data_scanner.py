from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .system_assigned_service_identity_data_scanner import (
    SystemAssignedServiceIdentityDataScanner,
    SystemAssignedServiceIdentityDataScannerDict,
)


class DataScanner(SdkBaseModel):
    """The data scanner resource used by Defender for Storage to scan data for malware and sensitive data discovery."""

    properties: Optional[dict[str, Any]] = UNSET
    """Data scanner resource properties."""

    identity: Optional[SystemAssignedServiceIdentityDataScanner] = UNSET
    """The managed service identities assigned to this resource."""


class DataScannerDict(TypedDict):
    properties: NotRequired[dict[str, Any]]
    identity: NotRequired[SystemAssignedServiceIdentityDataScannerDict]
