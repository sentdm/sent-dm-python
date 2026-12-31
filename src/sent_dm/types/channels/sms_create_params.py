# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo
from .market_compliance_param import MarketComplianceParam
from .sms_number_request_param import SMSNumberRequestParam

__all__ = ["SMSCreateParams"]


class SMSCreateParams(TypedDict, total=False):
    number_type: Required[Literal["LOCAL", "TOLL_FREE", "SHORT_CODE", "ALPHANUMERIC", "TEN_DLC", "MOBILE", "10DLC"]]
    """Sender type. Decides the provisioning flow and what compliance is asked for.

    [Required] so the published document says so. The validator has always demanded
    it, but requiredness reached the schema by matching a rule to a property name —
    which works for country, whose wire name is its camel-cased C# name, and
    silently does not for number_type. A client generating a request from our
    OpenAPI therefore sent what the document called sufficient and was answered 400.

    - `LOCAL` - A geographic number for the country. The ordinary choice:
      recognisable to recipients, and available almost everywhere.
    - `TOLL_FREE` - A toll-free number. High throughput and no per-country
      registration, but US toll-free traffic goes through its own verification.
    - `SHORT_CODE` - A short code — five or six digits, leased rather than
      provisioned. Highest throughput, longest lead time, and the most expensive.
    - `ALPHANUMERIC` - A sender name rather than a number, up to 11 characters.
      Recipients cannot reply. Not available in every country, and several require
      it to be pre-registered with documents.
    - `TEN_DLC` - A US 10-digit long code registered with The Campaign Registry. The
      only sender type that registers with a compliance regime, so it is the only
      one whose market declares `compliance.brand` and `compliance.campaign`.
    - `MOBILE` - A mobile number. Where a country distinguishes it from a landline,
      some carriers treat mobile traffic differently.
    - `10DLC` - The industry's spelling of `TEN_DLC`, accepted so an integrator can
      send the term it knows. Resolves to the same market.
    """

    area_codes: Optional[SequenceNotStr[str]]
    """The area codes to put this sender in, in your own order of preference, e.g.

    ["415", "628"] for the US or ["20"] for London. Omit it and a number is claimed
    anywhere in the country.

    Ordered, and the order is the request. The claim tries each code in turn and
    stops at the first that yields a number. Nothing sorts the list and a code
    listed twice is refused.

    One to fifty entries, each the area code as digits: 415, with the trunk prefix
    as 020, or with the country's dialing prefix as +1415 (all are stored as the
    bare code). A dialing prefix from a different country than country is refused.
    Each code is checked against the country's numbering plan: it must start real
    local or mobile numbers there, so toll-free and premium ranges, service codes
    and another country's codes are refused with a reason.

    LOCAL senders in any country, and US TEN_DLC senders. No other sender type has a
    geographic area code, and the list is refused with one rather than accepted and
    dropped.

    Honoured exactly or not at all. Ask for 415 and you get a 415 number or you get
    none, never a neighbouring code you did not name. A miss leaves the market with
    no sender yet and the codes recorded on it, so it is filled when stock appears
    rather than filled now from somewhere else. Many countries outside North America
    require address or business documents before a local number can be bought, which
    can delay or prevent the fill.
    """

    compliance: MarketComplianceParam
    """The compliance values a market registers with.

    `brand` and `campaign` apply to US `TEN_DLC`; other markets use keys from their
    own requirements for answers. Upload files separately.
    """

    country: str
    """ISO 3166-1 alpha-2 country the sender operates in.

    Required on `POST /v3/channels/sms`. On
    `POST /v3/channels/{channel}/{country}/{type}` the market is the path, and the
    path's country is used over this one.
    """

    numbers: Optional[Iterable[SMSNumberRequestParam]]
    """
    The numbers to assign, one entry per area code, e.g. [{"area_code": "212",
    "quantity": 2}, {"area_code": "415"}, {"quantity": 1}]: two numbers in 212, one
    in 415 and one in any area code. quantity defaults to 1, and an entry without
    area_code means any area code. Omit numbers for one number.

    Only with LOCAL or TEN_DLC, and not together with area_codes. Each area code is
    validated against country the same way area_codes is and may appear once, and at
    most one entry may leave area_code out. For an existing LOCAL market this call
    returns 409; add numbers at the market's /numbers route. US TEN_DLC numbers are
    assigned when the campaign is approved. Not available when the profile inherits
    the organization's campaign. The sum of all quantities must not exceed 49.
    """

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    sender_value: Optional[str]
    """The sender's identity where the caller chooses it.

    Required when number_type is ALPHANUMERIC, with at least one letter; optional
    for carrier-assigned types, which are procured afterwards. A number is accepted
    only when this account already holds it.
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]
