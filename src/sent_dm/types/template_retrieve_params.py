# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["TemplateRetrieveParams"]


class TemplateRetrieveParams(TypedDict, total=False):
    version: Optional[int]
    """The one version to return in versions, a number from 1.

    Without it, the latest version and each older one a channel still needs. A
    legacy template has version 1 only.
    """

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]
