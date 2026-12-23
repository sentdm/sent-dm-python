# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

from typing import Optional, List

from .pagination_meta import PaginationMeta

from .sender_profile import SenderProfile

__all__ = ["SenderProfilesList"]

class SenderProfilesList(BaseModel):
    """A paginated list of sender profiles."""
    pagination: Optional[PaginationMeta] = None
    """Pagination metadata for list responses"""

    sender_profiles: Optional[List[SenderProfile]] = None
    """The sender_profiles on this page."""