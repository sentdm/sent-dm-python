# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from .tcr_brand_relationship import TcrBrandRelationship

from .tcr_vertical import TcrVertical

from typing import Optional, Iterable

from .destination_country_param import DestinationCountryParam

from typing_extensions import TypedDict, Annotated, Required

from .._utils import PropertyInfo

__all__ = ["BrandComplianceInfoParam"]

class BrandComplianceInfoParam(TypedDict, total=False):
    """Compliance and TCR information for brand registration"""
    brand_relationship: Required[Annotated[TcrBrandRelationship, PropertyInfo(alias="brandRelationship")]]

    vertical: Required[TcrVertical]

    destination_countries: Annotated[Optional[Iterable[DestinationCountryParam]], PropertyInfo(alias="destinationCountries")]
    """List of destination countries for messaging"""

    is_tcr_application: Annotated[Optional[bool], PropertyInfo(alias="isTcrApplication")]
    """Whether this is a TCR (Campaign Registry) application"""

    notes: Optional[str]
    """Additional notes about the business or use case"""

    phone_number_prefix: Annotated[Optional[str], PropertyInfo(alias="phoneNumberPrefix")]
    """Phone number prefix for messaging (e.g., "+1")"""