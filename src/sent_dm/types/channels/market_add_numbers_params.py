# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict, Literal, Required, Annotated

from typing import Iterable, Optional

from .sms_number_request_param import SMSNumberRequestParam

from ..._utils import PropertyInfo

__all__ = ["MarketAddNumbersParams"]

class MarketAddNumbersParams(TypedDict, total=False):
    channel: Required[Literal["sms"]]

    country: Required[str]

    numbers: Required[Iterable[SMSNumberRequestParam]]
    """The numbers, one entry per area code, e.g.

    [{"area_code": "415", "quantity": 2}, {"quantity": 1}]. quantity defaults to 1,
    and an entry without area_code means any area code. Required.

    POST adds them to what the market or campaign already asks for; PATCH replaces
    that list with them, and has to cover every number already held, since none is
    ever released. The sum of all quantities must not exceed 49.
    """

    idempotency_key: Required[Annotated[str, PropertyInfo(alias="Idempotency-Key")]]

    campaign_id: Optional[str]
    """The campaign to add the numbers to, as campaigns[].id reports it.

    Required on SMS US TEN_DLC, where every number belongs to a campaign; refused on
    a market without campaigns.
    """

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]