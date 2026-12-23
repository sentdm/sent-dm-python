# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

from typing import Optional, List

from .pagination_meta import PaginationMeta

from .profile_detail import ProfileDetail

__all__ = ["ProfilesList"]

class ProfilesList(BaseModel):
    """The profiles in the organization."""
    pagination: Optional[PaginationMeta] = None
    """Pagination metadata for list responses"""

    profiles: Optional[List[ProfileDetail]] = None
    """The profiles on this page."""