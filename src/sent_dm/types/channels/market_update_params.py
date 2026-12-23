# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ..._utils import PropertyInfo
from .market_compliance_param import MarketComplianceParam

__all__ = ["MarketUpdateParams"]


class MarketUpdateParams(TypedDict, total=False):
    channel: Required[str]

    country: Required[str]

    compliance: MarketComplianceParam
    """The compliance values a market registers with.

    `brand` and `campaign` apply to US `TEN_DLC`; other markets use keys from their
    own requirements for answers. Upload files separately.
    """

    sandbox: bool

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]
