# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["BillingContactInfoParam"]


class BillingContactInfoParam(TypedDict, total=False):
    """
    Legacy contact validated on explicit profile billing selections at creation and on
    switches to profile billing. Supplying a contact does not update invoice delivery.
    """

    email: Required[str]
    """Required for validation.

    This legacy field does not change the invoice recipient.
    """

    name: Required[str]
    """Full name of the billing contact or company (required)"""

    address: Optional[str]
    """Billing address (optional).

    Free-form text including street, city, state, postal code, and country.
    """

    phone: Optional[str]
    """Phone number for the billing contact (optional)"""
