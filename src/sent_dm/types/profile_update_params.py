# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Annotated, TypedDict

from .._utils import PropertyInfo
from .payment_details_param import PaymentDetailsParam
from .brands_brand_data_param import BrandsBrandDataParam
from .billing_contact_info_param import BillingContactInfoParam

__all__ = ["ProfileUpdateParams"]


class ProfileUpdateParams(TypedDict, total=False):
    allow_contact_sharing: Optional[bool]
    """Deprecated.

    Accepted and ignored. Contact and template sharing between sender profiles is
    gone — a profile sees only what it owns, and the organization still sees all of
    its profiles' contacts and templates through read-time widening. The four
    columns behind these flags were dropped by M260720120000.

    Retired the same way as SendingPhoneNumberProfileId, and for the same reason:
    the properties stay bound so an SDK that assigns them keeps compiling, and a 400
    would break a working integration over a capability that is gone regardless.
    Every profile reports all four as false, so a caller that checks its own write
    can see it did not take.
    """

    allow_number_change_during_onboarding: Optional[bool]
    """Whether number changes are allowed during onboarding (optional)"""

    allow_template_sharing: Optional[bool]

    billing_contact: Optional[BillingContactInfoParam]
    """
    Legacy contact validated on explicit profile billing selections at creation and
    on switches to profile billing. Supplying a contact does not update invoice
    delivery.
    """

    billing_model: Optional[str]
    """
    Billing model: profile, organization, or profile_and_organization (optional).
    Switching to either profile billing model requires billing_contact.

    - "organization": the organization's billing details are used; no profile-level
      billing info needed.
    - "profile": the profile is billed independently.
    - "profile_and_organization": the profile is billed first with the organization
      as fallback.
    """

    brand: Optional[BrandsBrandDataParam]
    """Brand and KYC data grouped into contact, business, and compliance sections"""

    description: Optional[str]
    """Profile description (optional)"""

    icon: Optional[str]
    """HTTP or HTTPS icon URL. On PATCH, an empty string clears it."""

    inherit_contacts: Optional[bool]

    inherit_tcr_brand: Optional[bool]
    """Whether this profile inherits TCR brand from organization (optional)"""

    inherit_tcr_campaign: Optional[bool]
    """Whether this profile inherits TCR campaign from organization (optional)"""

    inherit_templates: Optional[bool]

    name: Optional[str]
    """Profile name (optional)"""

    payment_details: Optional[PaymentDetailsParam]
    """Deprecated.

    Omit this field. No card is registered or forwarded to a payment processor.
    """

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    sending_phone_number: Optional[str]
    """Direct phone number for SMS sending (optional).

    Replace a US sender with another US number. With no US sender, a first non-US
    assignment appears in GET /v3/channels/sms and leaves the profile's US
    sending_phone_number null. An empty string alongside another supported edit
    releases the current US sender. Empty input alone returns 400. Omission, null
    and whitespace leave the number unchanged.
    """

    sending_phone_number_profile_id: Optional[str]
    """Deprecated.

    Accepted and ignored. Sender borrowing is gone: a profile cannot send from
    another profile's SMS number. This field reads back as null. A request with only
    retired fields returns 400.

    Give the profile a sender of its own instead: POST /v3/channels/sms with the
    x-profile-id header naming it.
    """

    sending_whatsapp_number_profile_id: Optional[str]

    short_name: Optional[str]
    """Set to an empty string to clear.

    Omit or send null to leave unchanged. A new name must be 3–11 ASCII letters,
    digits and spaces, including at least one letter. Whitespace alone is ignored.
    """

    whatsapp_phone_number: Optional[str]
    """Direct phone number for WhatsApp sending (optional).

    An empty string clears it. The profile changes after the inventory transfer
    succeeds. A replacement needs its own Meta registration before it can send.
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]
