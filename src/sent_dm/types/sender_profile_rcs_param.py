# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

from .._types import SequenceNotStr
from .channels.rcs_address_param import RcsAddressParam

__all__ = ["SenderProfileRcsParam"]


class SenderProfileRcsParam(TypedDict, total=False):
    """An empty object or an object with only null values defers setup.

    For a full application supply every field except hosting_region, billing_category and opt_in_screenshot_url. Supply nonblank text, a complete official address, HTTP or HTTPS URLs and at least one sample message.
    """

    description: Required[Optional[str]]

    agent_use_case: Optional[str]
    """
    Use case after trimming, case-insensitive: VERIFICATION, NOTIFICATIONS,
    MARKETING, MULTI_USE.
    """

    banner_url: Optional[str]

    billing_category: Optional[str]
    """
    Billing category after trimming, case-insensitive: CONVERSATIONAL,
    SINGLE_MESSAGE, BASIC_MESSAGE.
    """

    brand_color: Optional[str]

    brand_email: Optional[str]

    brand_name: Optional[str]

    brand_phone_number: Optional[str]

    brief_company_description: Optional[str]

    company_ein: Optional[str]

    contact_name_and_title: Optional[str]

    customer_support_email: Optional[str]

    customer_support_phone_number: Optional[str]

    display_name: Optional[str]

    entity_type: Optional[str]

    help_message: Optional[str]

    hosting_region: Optional[str]
    """Region after trimming, case-insensitive: us, eu."""

    logo_url: Optional[str]

    official_address: Optional[RcsAddressParam]
    """For a new application supply street, city, state, postal_code and country.

    Older records may omit address fields.
    """

    opt_in_process_description: Optional[str]

    opt_in_screenshot_url: Optional[str]
    """Optional — uploaded separately and its URL may not be known at submission time."""

    privacy_policy_url: Optional[str]

    sample_messages: Optional[SequenceNotStr[str]]

    start_message: Optional[str]

    stop_message: Optional[str]

    terms_and_conditions_url: Optional[str]

    website_url: Optional[str]
