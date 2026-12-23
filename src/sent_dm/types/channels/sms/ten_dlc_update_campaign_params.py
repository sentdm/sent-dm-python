# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ...._utils import PropertyInfo

__all__ = ["TenDlcUpdateCampaignParams", "Body"]


class TenDlcUpdateCampaignParams(TypedDict, total=False):
    body: Required[Body]
    """The fields to change, at the top level.

    Partial: a field left out keeps its value.
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]


class Body(total=False):
    """The fields to change, at the top level.

    Partial: a field left out keeps its value.
    """

    pass
