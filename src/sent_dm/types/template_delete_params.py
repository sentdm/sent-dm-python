# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["TemplateDeleteParams"]


class TemplateDeleteParams(TypedDict, total=False):
    delete_from_meta: Optional[bool]
    """
    Whether to also delete the template from WhatsApp/Meta (optional, defaults to
    false)
    """

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]
