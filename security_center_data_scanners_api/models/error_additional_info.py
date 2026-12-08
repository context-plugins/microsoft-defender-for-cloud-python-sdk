from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorAdditionalInfo(SdkBaseModel):
    """The resource management error additional info."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The additional info type."""

    info: Optional[dict[str, Any]] = UNSET
    """The additional info."""


class ErrorAdditionalInfoDict(TypedDict):
    type_: NotRequired[str]
    info: NotRequired[dict[str, Any]]
