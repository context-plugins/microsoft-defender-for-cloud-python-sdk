from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .common_cloud_error_body_variant_zpeerp import (
    CommonCloudErrorBodyVariantZpeerp,
    CommonCloudErrorBodyVariantZpeerpDict,
)


class CommonCloudErrorError(SdkBaseModel):
    """Common error response for all Azure Resource Manager APIs to return error details for failed operations. (This
    also follows the OData error response format.)."""

    error: Optional[CommonCloudErrorBodyVariantZpeerp] = UNSET
    """The error object."""


class CommonCloudErrorErrorDict(TypedDict):
    error: NotRequired[CommonCloudErrorBodyVariantZpeerpDict]
