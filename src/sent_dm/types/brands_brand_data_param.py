# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from .brand_compliance_info_param import BrandComplianceInfoParam

from .brand_contact_info_param import BrandContactInfoParam

from typing import Optional, Union

from .brand_business_info_param import BrandBusinessInfoParam

from typing_extensions import TypeAliasType, TypeAlias, TypedDict, Required

__all__ = ["BrandsBrandDataParam", "Business"]

Business: TypeAlias = Union[BrandBusinessInfoParam, Optional[object]]

class BrandsBrandDataParam(TypedDict, total=False):
    """Brand and KYC data grouped into contact, business, and compliance sections"""
    compliance: Required[BrandComplianceInfoParam]
    """Compliance and TCR information for brand registration"""

    contact: Required[BrandContactInfoParam]
    """Contact information for brand KYC"""

    business: Optional[Business]
    """Business details and address information"""