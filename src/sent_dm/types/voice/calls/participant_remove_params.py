# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ...._utils import PropertyInfo

__all__ = ["ParticipantRemoveParams"]


class ParticipantRemoveParams(TypedDict, total=False):
    id: Required[str]

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]
