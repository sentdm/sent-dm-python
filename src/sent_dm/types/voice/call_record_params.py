# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict, Literal, Annotated

from ..._utils import PropertyInfo

__all__ = ["CallRecordParams"]

class CallRecordParams(TypedDict, total=False):
    action: Literal["start", "stop"]
    """start or stop, trimmed and matched ignoring case."""

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]