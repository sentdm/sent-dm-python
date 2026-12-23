# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict, Literal, Required, Annotated

from .market_compliance_param import MarketComplianceParam

from ..._utils import PropertyInfo

__all__ = ["MarketUpdateParams"]

class MarketUpdateParams(TypedDict, total=False):
    channel: Required[Literal["sms"]]

    country: Required[str]

    compliance: MarketComplianceParam
    """The compliance values a market registers with.

    `brand` and `campaign` apply to US `TEN_DLC`; other markets use keys from their
    own requirements for answers. Upload files separately.
    """

    sandbox: bool

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]