from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_scanner import DataScanner, DataScannerDict


class DataScannerList(SdkBaseModel):
    """List of data scanner resources."""

    value: list[DataScanner]
    """The list of data scanner resources."""

    next_link: Optional[str] = Field(default=UNSET, alias="nextLink")
    """The URI to fetch the next page."""


class DataScannerListDict(TypedDict):
    value: list[DataScannerDict]
    next_link: NotRequired[str]
