# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["WebhookTestParams"]


class WebhookTestParams(TypedDict, total=False):
    event_type: str

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]
