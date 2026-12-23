# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict, Literal, Annotated, TypeAliasType, TypeAlias, Required

from typing import Optional, Union

from .._utils import PropertyInfo

from .billing_contact_info_param import BillingContactInfoParam

from .brands_brand_data_param import BrandsBrandDataParam

from .payment_details_param import PaymentDetailsParam

__all__ = ["ProfileCreateParams", "BillingContact", "Brand", "PaymentDetails", "WhatsappBusinessAccount", "WhatsappBusinessAccountSentDmServicesEndpointsCustomerApIv3ProfilesRequestsWhatsappBusinessAccountCredentials"]

class ProfileCreateParams(TypedDict, total=False):
    allow_contact_sharing: Optional[bool]
    """Deprecated.

    Accepted and ignored. Contact and template sharing between sender profiles is
    gone — a profile sees only what it owns, and the organization still sees all of
    its profiles' contacts and templates through read-time widening. The four
    columns behind these flags were dropped by M260720120000.

    Bound rather than dropped so the properties survive on the wire and in a
    generated client: an SDK that assigns them keeps compiling, which is the
    compatibility this exists for. Deliberately not refused either — a 400 would
    break an integration that is otherwise working, and the capability they ask for
    is gone either way. Same rule as SendingPhoneNumberProfileId.

    The read is what makes this survivable: every profile reports all four as false,
    so a caller that checks its own write can see it did not take. Requests carrying
    one are logged, so we can tell when nobody sends them any more and the fields
    can go for real.
    """

    allow_template_sharing: Optional[bool]

    billing_contact: Optional[BillingContact]
    """
    Required for validation when explicitly selecting profile or
    profile_and_organization. This legacy field does not change the invoice
    recipient.
    """

    billing_model: Optional[Literal["profile", "organization", "profile_and_organization"]]
    """
    Billing model: profile, organization, or profile_and_organization (default:
    profile). Explicitly selecting either profile billing model requires
    billing_contact. Omitting the model does not.

    - "organization": the organization's billing details are used; no profile-level
      billing info needed.
    - "profile": the profile is billed independently.
    - "profile_and_organization": the profile is billed first with the organization
      as fallback.
    """

    brand: Optional[Brand]
    """
    Brand and KYC information for this profile (optional). When provided, creates
    the brand associated with this profile. Cannot be set when inherit_tcr_brand is
    true.
    """

    description: Optional[str]
    """Profile description (optional)"""

    icon: Optional[str]
    """Profile icon URL (optional)"""

    inherit_contacts: Optional[bool]

    inherit_tcr_brand: Optional[bool]
    """Whether this profile inherits TCR brand from organization (default: false)"""

    inherit_tcr_campaign: Optional[bool]
    """Whether this profile inherits TCR campaign from organization (default: false)"""

    inherit_templates: Optional[bool]

    name: str
    """Profile name (required)"""

    payment_details: Optional[PaymentDetails]
    """Deprecated.

    Omit this field. No card is registered or forwarded to a payment processor.
    """

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    short_name: Optional[str]
    """Profile short name/abbreviation (optional).

    Must be 3–11 characters, contain only letters, numbers, and spaces, and include
    at least one letter. Example: "SALES", "Mkt 2", "Support1".
    """

    whatsapp_business_account: Optional[WhatsappBusinessAccount]
    """
    Direct WhatsApp Business Account credentials for this profile. When omitted, the
    profile is created without a WhatsApp account.
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]

BillingContact: TypeAlias = Union[BillingContactInfoParam, Optional[object]]

Brand: TypeAlias = Union[BrandsBrandDataParam, Optional[object]]

PaymentDetails: TypeAlias = Union[PaymentDetailsParam, Optional[object]]

class WhatsappBusinessAccountSentDmServicesEndpointsCustomerApIv3ProfilesRequestsWhatsappBusinessAccountCredentials(TypedDict, total=False):
    """
    Direct WhatsApp Business Account credentials for a profile.
    An omitted account leaves WhatsApp unconfigured; it is never inherited.
    Credentials must be obtained from Meta Business Manager by creating a System User with
    whatsapp_business_messaging and whatsapp_business_management scopes.
    """
    access_token: Required[str]
    """
    System User access token with whatsapp_business_messaging and
    whatsapp_business_management permissions. This value is stored securely and
    never returned in API responses.
    """

    waba_id: Required[str]
    """WhatsApp Business Account ID from Meta Business Manager"""

    phone_number_id: Optional[str]
    """
    Phone Number ID of an existing number already registered under this WABA in Meta
    Business Manager. Optional — when omitted, a number will be provisioned from our
    pool and registered in the WABA during the onboarding flow. When provided, the
    number must already exist in the WABA.
    """

WhatsappBusinessAccount: TypeAlias = Union[WhatsappBusinessAccountSentDmServicesEndpointsCustomerApIv3ProfilesRequestsWhatsappBusinessAccountCredentials, Optional[object]]