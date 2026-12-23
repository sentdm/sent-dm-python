# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["ProfileCompleteParams"]


class ProfileCompleteParams(TypedDict, total=False):
    web_hook_url: Required[Annotated[str, PropertyInfo(alias="webHookUrl")]]
    """Public HTTPS callback.

    Local and private destinations, numeric host shortcuts and restricted ports are
    rejected.
    """

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]
