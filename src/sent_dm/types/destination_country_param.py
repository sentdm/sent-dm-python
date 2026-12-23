# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict, Annotated

from .._utils import PropertyInfo

__all__ = ["DestinationCountryParam"]

class DestinationCountryParam(TypedDict, total=False):
    id: str

    is_main: Annotated[bool, PropertyInfo(alias="isMain")]