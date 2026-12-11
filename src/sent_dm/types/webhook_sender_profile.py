# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional

from .._models import BaseModel

__all__ = ["WebhookSenderProfile"]


class WebhookSenderProfile(BaseModel):
    """Deprecated: no longer returned.

    The events a version 1 webhook's sender profile copies received.
    """

    event_filters: Optional[Dict[str, List[str]]] = None

    event_types: Optional[List[str]] = None
