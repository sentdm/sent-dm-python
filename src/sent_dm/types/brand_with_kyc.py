# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional

from .brand_business import BrandBusiness

from typing_extensions import TypeAliasType, TypeAlias, Literal

from .brand_compliance import BrandCompliance

from .brand_contact import BrandContact

from .._models import BaseModel

from datetime import datetime

__all__ = ["BrandWithKYC", "Business", "Compliance", "Contact"]

Business: TypeAlias = Union[BrandBusiness, Optional[object], None]

Compliance: TypeAlias = Union[BrandCompliance, Optional[object], None]

Contact: TypeAlias = Union[BrandContact, Optional[object], None]

class BrandWithKYC(BaseModel):
    """
    Brand response with nested contact, business, and compliance sections — mirrors the request structure.
    """
    id: Optional[str] = None
    """Unique identifier for the brand"""

    business: Optional[Business] = None
    """Business details and address information"""

    compliance: Optional[Compliance] = None
    """Compliance and TCR-related information"""

    contact: Optional[Contact] = None
    """Contact information for the brand"""

    created_at: Optional[datetime] = None
    """When the brand was created"""

    csp_id: Optional[str] = None
    """Deprecated and scheduled for removal.

    Identifies the Campaign Service Provider that registered the brand, which is
    Sent, so the value is the same for every brand and every account. Nothing on
    your side can act on it and there is no replacement. Stop reading it.
    """

    identity_status: Optional[Literal["SELF_DECLARED", "UNVERIFIED", "VERIFIED", "VETTED_VERIFIED"]] = None
    """TCR brand identity verification status"""

    is_inherited: Optional[bool] = None
    """Whether this brand is inherited from the parent organization"""

    status: Optional[Literal["ACTIVE", "INACTIVE", "SUSPENDED"]] = None
    """TCR brand status"""

    submitted_at: Optional[datetime] = None
    """When the brand was submitted to TCR"""

    submitted_to_tcr: Optional[bool] = None
    """Whether this brand has been submitted to TCR"""

    tcr_brand_id: Optional[str] = None
    """TCR brand ID (populated after TCR submission)"""

    universal_ein: Optional[str] = None
    """Universal EIN from TCR"""

    updated_at: Optional[datetime] = None
    """When the brand was last updated"""