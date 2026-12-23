# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ...._utils import PropertyInfo

__all__ = ["TenDlcAddCampaignParams", "Body"]


class TenDlcAddCampaignParams(TypedDict, total=False):
    body: Required[Body]
    """The campaign's fields, at the top level.

    Reuse an `Idempotency-Key` on identical retries to replay a stored success.
    """

    idempotency_key: Required[Annotated[str, PropertyInfo(alias="Idempotency-Key")]]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]


class Body(total=False):
    """The campaign's fields, at the top level.

    Reuse an `Idempotency-Key` on identical retries to replay a stored success.
    """

    pass
