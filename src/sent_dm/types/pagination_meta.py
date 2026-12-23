# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional

from .pagination_cursors import PaginationCursors

from typing_extensions import TypeAliasType, TypeAlias

from .._models import BaseModel

__all__ = ["PaginationMeta", "Cursors"]

Cursors: TypeAlias = Union[PaginationCursors, Optional[object], None]

class PaginationMeta(BaseModel):
    """Pagination metadata for list responses"""
    cursors: Optional[Cursors] = None
    """Always null.

    v3 pages by page and page_size; no endpoint has ever produced a cursor, so
    nothing was ever populated here.

    Retained because every paginated v3 response published "cursors": null, and a
    field going from null to absent is the kind of difference that is invisible
    until some client's schema validation is stricter than ours. It is deprecated
    rather than removed so that stops being true on a date somebody chooses.
    """

    has_more: Optional[bool] = None
    """Whether there are more pages after this one"""

    page: Optional[int] = None
    """Current page number (1-indexed)"""

    page_size: Optional[int] = None
    """Number of items per page"""

    total_count: Optional[int] = None
    """Total number of items across all pages"""

    total_pages: Optional[int] = None
    """Total number of pages"""