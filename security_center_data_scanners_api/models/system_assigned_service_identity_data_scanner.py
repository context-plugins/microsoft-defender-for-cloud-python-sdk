from __future__ import annotations

from typing import Any
from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SystemAssignedServiceIdentityDataScanner(SdkBaseModel):
    """The managed service identities assigned to this resource."""

    principal_id: Optional[UUID] = Field(default=UNSET, alias="principalId")
    """The service principal ID of the system assigned identity. This property will only be provided for a system
    assigned identity."""

    tenant_id: Optional[UUID] = Field(default=UNSET, alias="tenantId")
    """The tenant ID of the system assigned identity. This property will only be provided for a system assigned
    identity."""

    type_: Any = Field(alias="type")


class SystemAssignedServiceIdentityDataScannerDict(TypedDict):
    principal_id: NotRequired[UUID]
    tenant_id: NotRequired[UUID]
    type_: Any
