# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

from typing import Optional, List

from .webhook_delivery import WebhookDelivery

from .pagination_meta import PaginationMeta

__all__ = ["WebhookEventsList"]

class WebhookEventsList(BaseModel):
    """A paginated list of webhook delivery records."""
    events: Optional[List[WebhookDelivery]] = None
    """The events on this page."""

    pagination: Optional[PaginationMeta] = None
    """Pagination metadata for list responses"""