# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict, Literal, Annotated

from .._utils import PropertyInfo

__all__ = ["UserInviteParams"]

class UserInviteParams(TypedDict, total=False):
    email: str
    """User email address (required)"""

    name: str
    """User full name (required)"""

    role: Literal["admin", "billing", "developer"]
    """User role: admin, billing, or developer (required)"""

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]