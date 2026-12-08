from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .common_cloud_error_body import CommonCloudErrorBody, CommonCloudErrorBodyDict
from .error_additional_info import ErrorAdditionalInfo, ErrorAdditionalInfoDict


class CommonCloudErrorBodyVariantZpeerp(SdkBaseModel):
    """The error object."""

    code: Optional[str] = UNSET
    """The error code."""

    message: Optional[str] = UNSET
    """The error message."""

    target: Optional[str] = UNSET
    """The error target."""

    details: Optional[list[CommonCloudErrorBody]] = UNSET
    """The error details."""

    additional_info: Optional[list[ErrorAdditionalInfo]] = Field(default=UNSET, alias="additionalInfo")
    """The error additional info."""


class CommonCloudErrorBodyVariantZpeerpDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
    target: NotRequired[str]
    details: NotRequired[list[CommonCloudErrorBodyDict]]
    additional_info: NotRequired[list[ErrorAdditionalInfoDict]]
