from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .system_assigned_service_identity2 import SystemAssignedServiceIdentity2, SystemAssignedServiceIdentity2Dict


class DataScanner(SdkBaseModel):
    """The data scanner resource used by Defender for Storage to scan data for malware and sensitive data discovery."""

    properties: Optional[Any] = UNSET
    """Data scanner resource properties."""

    identity: Optional[SystemAssignedServiceIdentity2] = UNSET
    """The managed service identities assigned to this resource."""


class DataScannerDict(TypedDict):
    properties: NotRequired[Any]
    identity: NotRequired[SystemAssignedServiceIdentity2Dict]
