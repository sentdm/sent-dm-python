# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict, Literal, Annotated, TypeAliasType, TypeAlias

from typing import Optional, Union

from .._utils import PropertyInfo

from .billing_contact_info_param import BillingContactInfoParam

from .brands_brand_data_param import BrandsBrandDataParam

from .payment_details_param import PaymentDetailsParam

__all__ = ["ProfileUpdateParams", "BillingContact", "Brand", "PaymentDetails"]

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

    billing_contact: Optional[BillingContact]
    """Required when switching to profile or profile_and_organization.

    Validated but never saved. A request with only this field returns 400, including
    in sandbox.
    """

    billing_model: Optional[Literal["profile", "organization", "profile_and_organization"]]
    """
    Billing model: profile, organization, or profile_and_organization (optional).
    Switching to either profile billing model requires billing_contact.

    - "organization": the organization's billing details are used; no profile-level
      billing info needed.
    - "profile": the profile is billed independently.
    - "profile_and_organization": the profile is billed first with the organization
      as fallback.
    """

    brand: Optional[Brand]
    """
    Brand and KYC information for this profile (optional). When provided, creates or
    updates the brand associated with this profile. Cannot be set when
    inherit_tcr_brand is true. Once a brand has been submitted to TCR it cannot be
    modified.
    """

    description: Optional[str]
    """Profile description (optional)"""

    icon: Optional[str]
    """Profile icon URL (optional)"""

    inherit_contacts: Optional[bool]

    inherit_tcr_brand: Optional[bool]
    """Whether this profile inherits TCR brand from organization (optional)"""

    inherit_tcr_campaign: Optional[bool]
    """Whether this profile inherits TCR campaign from organization (optional)"""

    inherit_templates: Optional[bool]

    name: Optional[str]
    """Profile name (optional)"""

    payment_details: Optional[PaymentDetails]
    """Deprecated.

    Omit this field. No card is registered or forwarded to a payment processor.
    """

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    sending_phone_number: Optional[str]
    """Direct phone number for SMS sending (optional).

    Replace a US sender with another US number. Blank input leaves the current
    number in place and does not count as a change.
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
    """Direct phone number for WhatsApp sending (optional)"""

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]

BillingContact: TypeAlias = Union[BillingContactInfoParam, Optional[object]]

Brand: TypeAlias = Union[BrandsBrandDataParam, Optional[object]]

PaymentDetails: TypeAlias = Union[PaymentDetailsParam, Optional[object]]