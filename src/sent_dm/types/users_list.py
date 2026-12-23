# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

from typing import Optional, List

from .pagination_meta import PaginationMeta

from .user_response import UserResponse

__all__ = ["UsersList"]

class UsersList(BaseModel):
    """The users in the organization."""
    pagination: Optional[PaginationMeta] = None
    """Pagination metadata for list responses"""

    users: Optional[List[UserResponse]] = None
    """The users on this page."""