# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["TemplateRetrieveParams"]


class TemplateRetrieveParams(TypedDict, total=False):
    version: Optional[int]
    """
    For a template written as content (STL): the version whose definition and
    channel_definitions to return, a number from 1. Without it, what the template
    sends now. A legacy template refuses it.
    """

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]
