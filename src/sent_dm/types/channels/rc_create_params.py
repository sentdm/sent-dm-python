# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo
from .rcs_address_param import RcsAddressParam

__all__ = ["RcCreateParams"]


class RcCreateParams(TypedDict, total=False):
    agent_use_case: Literal["VERIFICATION", "NOTIFICATIONS", "MARKETING", "MULTI_USE"]
    """Which kind of traffic the agent carries.

    One of the accepted use cases; the error names the set.

    - `VERIFICATION` - One-time passcodes and identity checks. Expects no reply, and
      is held to the strictest delivery review.
    - `NOTIFICATIONS` - Transactional updates the recipient asked for — orders,
      deliveries, appointments, account activity.
    - `MARKETING` - Promotional content. Requires the clearest opt-in evidence of
      the four, because the carriers review consent hardest here.
    - `MULTI_USE` - More than one of the above from a single agent. Vetted against
      the strictest use case it covers, so declare it only if you genuinely need one
      agent to do several jobs.
    """

    banner_url: str

    brand_color: str
    """Primary brand colour, as #RRGGBB.

    Three-digit shorthand is refused: the value is submitted verbatim, so two
    spellings of one colour is only a way for the stored value to disagree with the
    form.
    """

    brand_email: str

    brand_name: str
    """The brand this agent presents over RCS.

    Not taken from your compliance.brand: a business may present a different brand
    on RCS than the one its 10DLC registration is filed against, and the carriers
    vet this one.
    """

    brand_phone_number: str
    """Brand number with surrounding whitespace trimmed.

    The routing phone_number also gets a leading plus when missing. Embedded spaces
    and punctuation are preserved.
    """

    brief_company_description: str

    company_ein: str

    contact_name_and_title: str

    customer_support_email: str

    customer_support_phone_number: str

    description: str
    """What the agent is for, shown to recipients. Capped by the carriers, not by us."""

    display_name: str
    """The name the agent shows in the messaging client."""

    entity_type: str

    help_message: str

    logo_url: str
    """Publicly reachable logo.

    It has to be fetchable without authentication at review time, so a URL behind a
    login passes this call and fails the review.
    """

    official_address: RcsAddressParam
    """For a new application supply street, city, state, postal_code and country.

    Older records may omit address fields.
    """

    opt_in_process_description: str
    """How recipients opt in, in prose. The carriers read this one."""

    opt_in_screenshot_url: Optional[str]
    """A screenshot of the opt-in, as a publicly fetchable URL."""

    privacy_policy_url: str
    """Required by US carriers. Must be an absolute http(s) URL they can fetch."""

    sample_messages: SequenceNotStr[str]
    """Examples of what the agent will send, for the review."""

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    start_message: str

    stop_message: str

    terms_and_conditions_url: str

    website_url: str
    """The brand's own site."""

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]
